"""Bidirectional External Issue Tracker integration for Miko (Personal Agent Studio).

Supports:
- GitHub Issues (via local `gh` CLI or GitHub REST API with PAT)
- GitLab Issues (via local `glab` CLI or GitLab REST API with self-hosted or gitlab.com host)
- Linear Issues (GraphQL API with Linear API Key)
- Jira Issues (REST API v3 with Site URL + Email + API Token)
- Quick URL Paste / Manual Issue binding (including Meego / Lark project URLs)

Workflow:
1. Pull / Import issues into local `linked_issues` table.
2. One-click dispatch: spins up an isolated Git Worktree + Agent Session + linked TODO with full issue context.
3. Bidirectional sync-back: push progress / completion summaries & PR/MR links back to the upstream issue as comments
   (and optionally close/transition the issue).
"""
import base64
import json
import logging
import os
import pathlib
import re
import shutil
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request

from miko.dot_frontdesk import infer_todo_workspace

LOG = logging.getLogger("personal-agent.issues")

_GH_URL_RE = re.compile(r"https?://github\.com/([^/\s]+)/([^/\s]+)/issues/(\d+)", re.I)
_GL_URL_RE = re.compile(r"https?://([^/\s]+)/(.+?)/-/issues/(\d+)", re.I)
_LINEAR_URL_RE = re.compile(r"https?://linear\.app/[^/\s]+/issue/([A-Z]+-\d+)", re.I)
_JIRA_URL_RE = re.compile(r"https?://([^/\s]+)/browse/([A-Z][A-Z0-9_]+-\d+)", re.I)
_MEEGO_URL_RE = re.compile(r"https?://(?:meego\.feishu\.cn|project\.feishu\.cn)/([^/\s]+)/[^/\s]+/detail/(\d+)", re.I)


def default_issue_config():
    return {
        "github": {"enabled": True, "repo": "", "token": ""},
        "gitlab": {"enabled": False, "host": "https://gitlab.com", "project": "", "token": ""},
        "linear": {"enabled": False, "api_key": "", "team": ""},
        "jira": {"enabled": False, "base_url": "", "email": "", "api_token": "", "jql": "assignee = currentUser() AND statusCategory != Done ORDER BY updated DESC"},
        "auto_comment_on_done": False,
    }


def _mask_secret(val):
    s = (val or "").strip()
    if not s:
        return ""
    if len(s) <= 8:
        return "••••"
    return f"{s[:4]}••••{s[-4:]}"


def _http_json(url, method="GET", headers=None, payload=None, timeout=15):
    hdrs = {"Accept": "application/json", "User-Agent": "Miko-PersonalAgentStudio/1.0"}
    if headers:
        hdrs.update(headers)
    data = None
    if payload is not None:
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        hdrs.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return json.loads(raw) if raw.strip() else {}
    except urllib.error.HTTPError as exc:
        body = ""
        try:
            body = exc.read().decode("utf-8", errors="replace")[:300]
        except Exception:
            pass
        raise RuntimeError(f"HTTP {exc.code}: {body or exc.reason}")
    except Exception as exc:
        raise RuntimeError(str(exc))


def parse_issue_url(url_str):
    """Best-effort parse of GitHub / GitLab / Linear / Jira / Meego issue URLs."""
    u = (url_str or "").strip()
    if not u:
        return None
    m = _GH_URL_RE.search(u)
    if m:
        owner, repo, num = m.group(1), m.group(2), m.group(3)
        return {
            "provider": "github",
            "repo": f"{owner}/{repo}",
            "number": num,
            "issue_key": f"{owner}/{repo}#{num}",
            "external_id": f"gh:{owner}/{repo}#{num}",
            "url": u,
        }
    m = _GL_URL_RE.search(u)
    if m:
        host, proj, num = m.group(1), m.group(2), m.group(3)
        return {
            "provider": "gitlab",
            "host": f"https://{host}",
            "repo": proj,
            "number": num,
            "issue_key": f"{proj}#{num}",
            "external_id": f"gl:{host}/{proj}#{num}",
            "url": u,
        }
    m = _LINEAR_URL_RE.search(u)
    if m:
        key = m.group(1).upper()
        return {
            "provider": "linear",
            "repo": key.split("-")[0],
            "number": key,
            "issue_key": key,
            "external_id": f"linear:{key}",
            "url": u,
        }
    m = _JIRA_URL_RE.search(u)
    if m:
        host, key = m.group(1), m.group(2).upper()
        return {
            "provider": "jira",
            "host": f"https://{host}",
            "repo": key.split("-")[0],
            "number": key,
            "issue_key": key,
            "external_id": f"jira:{host}/{key}",
            "url": u,
        }
    m = _MEEGO_URL_RE.search(u)
    if m:
        space, num = m.group(1), m.group(2)
        return {
            "provider": "meego",
            "repo": space,
            "number": num,
            "issue_key": f"MEEGO-{num}",
            "external_id": f"meego:{space}/{num}",
            "url": u,
        }
    return {
        "provider": "manual",
        "repo": "",
        "number": "",
        "issue_key": f"ISSUE-{int(time.time()) % 10000}",
        "external_id": u,
        "url": u,
    }


class IssueTracker:
    def __init__(self, store, orchestrator=None, worktrees=None, broadcast_fn=None):
        self.store = store
        self.orchestrator = orchestrator
        self.worktrees = worktrees
        self.broadcast = broadcast_fn or (lambda _ev: None)

    def _raw_config(self):
        saved = self.store.get_setting("issue_tracker_config")
        cfg = default_issue_config()
        if isinstance(saved, dict):
            for k in ("github", "gitlab", "linear", "jira"):
                if isinstance(saved.get(k), dict):
                    cfg[k].update(saved[k])
            if "auto_comment_on_done" in saved:
                cfg["auto_comment_on_done"] = bool(saved["auto_comment_on_done"])
        return cfg

    def get_public_config(self):
        """Return safe config with secrets masked (never leak raw tokens to browser)."""
        cfg = self._raw_config()
        gh_cli_ok = bool(shutil.which("gh"))
        glab_cli_ok = bool(shutil.which("glab"))
        return {
            "github": {
                "enabled": bool(cfg["github"].get("enabled", True)),
                "repo": cfg["github"].get("repo") or "",
                "has_token": bool(cfg["github"].get("token")),
                "token_masked": _mask_secret(cfg["github"].get("token")),
                "cli_available": gh_cli_ok,
            },
            "gitlab": {
                "enabled": bool(cfg["gitlab"].get("enabled", False)),
                "host": cfg["gitlab"].get("host") or "https://gitlab.com",
                "project": cfg["gitlab"].get("project") or "",
                "has_token": bool(cfg["gitlab"].get("token")),
                "token_masked": _mask_secret(cfg["gitlab"].get("token")),
                "cli_available": glab_cli_ok,
            },
            "linear": {
                "enabled": bool(cfg["linear"].get("enabled", False)),
                "team": cfg["linear"].get("team") or "",
                "has_token": bool(cfg["linear"].get("api_key")),
                "token_masked": _mask_secret(cfg["linear"].get("api_key")),
            },
            "jira": {
                "enabled": bool(cfg["jira"].get("enabled", False)),
                "base_url": cfg["jira"].get("base_url") or "",
                "email": cfg["jira"].get("email") or "",
                "jql": cfg["jira"].get("jql") or "",
                "has_token": bool(cfg["jira"].get("api_token")),
                "token_masked": _mask_secret(cfg["jira"].get("api_token")),
            },
            "auto_comment_on_done": bool(cfg.get("auto_comment_on_done", False)),
        }

    def update_config(self, patch):
        cfg = self._raw_config()
        if isinstance(patch.get("github"), dict):
            g = patch["github"]
            if "enabled" in g:
                cfg["github"]["enabled"] = bool(g["enabled"])
            if "repo" in g:
                cfg["github"]["repo"] = str(g["repo"] or "").strip()
            if "token" in g and str(g["token"]).strip() and "••••" not in str(g["token"]):
                cfg["github"]["token"] = str(g["token"]).strip()
            elif g.get("clear_token"):
                cfg["github"]["token"] = ""
        if isinstance(patch.get("gitlab"), dict):
            gl = patch["gitlab"]
            if "enabled" in gl:
                cfg["gitlab"]["enabled"] = bool(gl["enabled"])
            if "host" in gl:
                cfg["gitlab"]["host"] = str(gl["host"] or "https://gitlab.com").strip().rstrip("/")
            if "project" in gl:
                cfg["gitlab"]["project"] = str(gl["project"] or "").strip()
            if "token" in gl and str(gl["token"]).strip() and "••••" not in str(gl["token"]):
                cfg["gitlab"]["token"] = str(gl["token"]).strip()
            elif gl.get("clear_token"):
                cfg["gitlab"]["token"] = ""
        if isinstance(patch.get("linear"), dict):
            ln = patch["linear"]
            if "enabled" in ln:
                cfg["linear"]["enabled"] = bool(ln["enabled"])
            if "team" in ln:
                cfg["linear"]["team"] = str(ln["team"] or "").strip()
            if "api_key" in ln and str(ln["api_key"]).strip() and "••••" not in str(ln["api_key"]):
                cfg["linear"]["api_key"] = str(ln["api_key"]).strip()
            elif ln.get("clear_token"):
                cfg["linear"]["api_key"] = ""
        if isinstance(patch.get("jira"), dict):
            jr = patch["jira"]
            if "enabled" in jr:
                cfg["jira"]["enabled"] = bool(jr["enabled"])
            if "base_url" in jr:
                cfg["jira"]["base_url"] = str(jr["base_url"] or "").strip().rstrip("/")
            if "email" in jr:
                cfg["jira"]["email"] = str(jr["email"] or "").strip()
            if "jql" in jr:
                cfg["jira"]["jql"] = str(jr["jql"] or "").strip()
            if "api_token" in jr and str(jr["api_token"]).strip() and "••••" not in str(jr["api_token"]):
                cfg["jira"]["api_token"] = str(jr["api_token"]).strip()
            elif jr.get("clear_token"):
                cfg["jira"]["api_token"] = ""
        if "auto_comment_on_done" in patch:
            cfg["auto_comment_on_done"] = bool(patch["auto_comment_on_done"])

        self.store.set_setting("issue_tracker_config", cfg)
        pub = self.get_public_config()
        self.broadcast({"type": "issue_config_updated", "issueConfig": pub})
        return pub

    # ---------- Provider Fetchers ----------
    def _fetch_github_issues(self, cfg, repo="", limit=25):
        target_repo = (repo or cfg["github"].get("repo") or "").strip()
        token = (cfg["github"].get("token") or os.environ.get("GITHUB_TOKEN") or "").strip()
        items = []

        if target_repo and token:
            url = f"https://api.github.com/repos/{target_repo}/issues?state=open&per_page={min(50, limit)}"
            data = _http_json(url, headers={"Authorization": f"Bearer {token}", "X-GitHub-Api-Version": "2022-11-28"})
            for it in data if isinstance(data, list) else []:
                if "pull_request" in it:
                    continue
                num = it.get("number")
                items.append({
                    "provider": "github",
                    "external_id": f"gh:{target_repo}#{num}",
                    "issue_key": f"{target_repo}#{num}",
                    "repo": target_repo,
                    "title": it.get("title") or "",
                    "description": it.get("body") or "",
                    "url": it.get("html_url") or "",
                    "state": (it.get("state") or "open").lower(),
                    "labels": [lb.get("name") for lb in (it.get("labels") or []) if isinstance(lb, dict) and lb.get("name")],
                    "assignee": ((it.get("assignee") or {}).get("login") or ""),
                })
            return items

        if shutil.which("gh"):
            cmd = ["gh", "issue", "list", "--state", "open", "--limit", str(min(40, limit)), "--json", "number,title,body,url,state,labels,assignees"]
            if target_repo:
                cmd.extend(["-R", target_repo])
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
            if res.returncode == 0 and res.stdout.strip():
                arr = json.loads(res.stdout)
                for it in arr if isinstance(arr, list) else []:
                    num = it.get("number")
                    u = it.get("url") or ""
                    parsed = parse_issue_url(u)
                    rep = target_repo or (parsed.get("repo") if parsed else "")
                    items.append({
                        "provider": "github",
                        "external_id": f"gh:{rep}#{num}",
                        "issue_key": f"{rep}#{num}" if rep else f"#{num}",
                        "repo": rep,
                        "title": it.get("title") or "",
                        "description": it.get("body") or "",
                        "url": u,
                        "state": (it.get("state") or "open").lower(),
                        "labels": [lb.get("name") for lb in (it.get("labels") or []) if isinstance(lb, dict) and lb.get("name")],
                        "assignee": ((it.get("assignees") or [{}])[0].get("login") or "") if it.get("assignees") else "",
                    })
                return items
            raise RuntimeError((res.stderr or res.stdout or "gh issue list failed").strip()[:260])

        raise RuntimeError("请先在设置中配置 GitHub Repo + Token，或确保本机 `gh auth login` 已登录")

    def _fetch_gitlab_issues(self, cfg, limit=25):
        host = (cfg["gitlab"].get("host") or "https://gitlab.com").rstrip("/")
        project = (cfg["gitlab"].get("project") or "").strip()
        token = (cfg["gitlab"].get("token") or os.environ.get("GITLAB_TOKEN") or "").strip()
        if not token:
            raise RuntimeError("请先在设置中配置 GitLab Personal Access Token")
        hdrs = {"PRIVATE-TOKEN": token}
        if project:
            enc = urllib.parse.quote(project, safe="")
            url = f"{host}/api/v4/projects/{enc}/issues?state=opened&per_page={min(50, limit)}"
        else:
            url = f"{host}/api/v4/issues?scope=assigned_to_me&state=opened&per_page={min(50, limit)}"
        data = _http_json(url, headers=hdrs)
        items = []
        for it in data if isinstance(data, list) else []:
            iid = it.get("iid")
            ref_full = ((it.get("references") or {}).get("full") or f"{project}#{iid}").lstrip("#")
            rep = project or (ref_full.split("#")[0] if "#" in ref_full else "")
            items.append({
                "provider": "gitlab",
                "external_id": f"gl:{host}/{rep}#{iid}",
                "issue_key": ref_full or f"#{iid}",
                "repo": rep,
                "title": it.get("title") or "",
                "description": it.get("description") or "",
                "url": it.get("web_url") or "",
                "state": "open" if (it.get("state") or "") == "opened" else (it.get("state") or "open"),
                "labels": list(it.get("labels") or []),
                "assignee": ((it.get("assignee") or {}).get("username") or ""),
            })
        return items

    def _fetch_linear_issues(self, cfg, limit=25):
        api_key = (cfg["linear"].get("api_key") or os.environ.get("LINEAR_API_KEY") or "").strip()
        if not api_key:
            raise RuntimeError("请先在设置中配置 Linear API Key")
        team_filter = (cfg["linear"].get("team") or "").strip()
        query = """
        query($first: Int!) {
          issues(first: $first, filter: { state: { type: { nin: ["completed", "canceled"] } } }, orderBy: updatedAt) {
            nodes {
              id identifier title description url
              state { name type }
              team { key }
              assignee { name }
              labels { nodes { name } }
            }
          }
        }
        """
        resp = _http_json(
            "https://api.linear.app/graphql",
            method="POST",
            headers={"Authorization": api_key},
            payload={"query": query, "variables": {"first": min(50, limit)}},
        )
        nodes = (((resp.get("data") or {}).get("issues") or {}).get("nodes") or [])
        items = []
        for nd in nodes:
            tkey = ((nd.get("team") or {}).get("key") or "")
            if team_filter and tkey.lower() != team_filter.lower():
                continue
            ident = nd.get("identifier") or nd.get("id")
            items.append({
                "provider": "linear",
                "external_id": f"linear:{ident}",
                "issue_key": ident,
                "repo": tkey,
                "title": nd.get("title") or "",
                "description": nd.get("description") or "",
                "url": nd.get("url") or "",
                "state": ((nd.get("state") or {}).get("name") or "open").lower(),
                "labels": [lb.get("name") for lb in (((nd.get("labels") or {}).get("nodes")) or []) if lb.get("name")],
                "assignee": ((nd.get("assignee") or {}).get("name") or ""),
            })
        return items

    def _fetch_jira_issues(self, cfg, limit=25):
        base_url = (cfg["jira"].get("base_url") or "").rstrip("/")
        email = (cfg["jira"].get("email") or "").strip()
        token = (cfg["jira"].get("api_token") or "").strip()
        jql = (cfg["jira"].get("jql") or "assignee = currentUser() AND statusCategory != Done ORDER BY updated DESC").strip()
        if not (base_url and email and token):
            raise RuntimeError("请先在设置中配置 Jira Base URL、Email 与 API Token")
        auth = base64.b64encode(f"{email}:{token}".encode("utf-8")).decode("ascii")
        url = f"{base_url}/rest/api/3/search?jql={urllib.parse.quote(jql)}&maxResults={min(50, limit)}"
        data = _http_json(url, headers={"Authorization": f"Basic {auth}"})
        items = []
        for it in data.get("issues") or []:
            key = it.get("key") or ""
            flds = it.get("fields") or {}
            desc_raw = flds.get("description")
            desc_txt = desc_raw if isinstance(desc_raw, str) else json.dumps(desc_raw, ensure_ascii=False)[:2000] if desc_raw else ""
            items.append({
                "provider": "jira",
                "external_id": f"jira:{base_url}/{key}",
                "issue_key": key,
                "repo": ((flds.get("project") or {}).get("key") or ""),
                "title": flds.get("summary") or key,
                "description": desc_txt,
                "url": f"{base_url}/browse/{key}",
                "state": ((flds.get("status") or {}).get("name") or "open").lower(),
                "labels": list(flds.get("labels") or []),
                "assignee": ((flds.get("assignee") or {}).get("displayName") or ""),
            })
        return items

    def sync_provider(self, provider="all", repo=""):
        cfg = self._raw_config()
        targets = []
        if provider == "all":
            for p in ("github", "gitlab", "linear", "jira"):
                if cfg[p].get("enabled"):
                    targets.append(p)
        else:
            targets = [provider.lower()]

        added_total = 0
        updated_total = 0
        errors = {}
        for p in targets:
            try:
                if p == "github":
                    rows = self._fetch_github_issues(cfg, repo=repo)
                elif p == "gitlab":
                    rows = self._fetch_gitlab_issues(cfg)
                elif p == "linear":
                    rows = self._fetch_linear_issues(cfg)
                elif p == "jira":
                    rows = self._fetch_jira_issues(cfg)
                else:
                    continue
                for r in rows:
                    _, created = self.store.upsert_issue(r)
                    if created:
                        added_total += 1
                    else:
                        updated_total += 1
            except Exception as exc:
                errors[p] = str(exc)

        all_issues = self.store.list_issues(limit=120)
        self.broadcast({"type": "issues_updated", "issues": all_issues})
        return {
            "ok": len(errors) == 0 or (added_total + updated_total) > 0,
            "added": added_total,
            "updated": updated_total,
            "errors": errors,
            "issues": all_issues,
        }

    def import_issue(self, url="", title="", description="", provider="", issue_key="", repo="", cwd=""):
        """Import a single issue by URL (auto-fetching metadata from GitHub/GitLab/Linear/Jira when possible)
        or create a manually tracked issue."""
        u = (url or "").strip()
        parsed = parse_issue_url(u) if u else None
        eff_provider = (provider or (parsed.get("provider") if parsed else "") or "manual").strip().lower()
        eff_key = (issue_key or (parsed.get("issue_key") if parsed else "") or "").strip()
        eff_repo = (repo or (parsed.get("repo") if parsed else "") or "").strip()
        eff_title = (title or "").strip()
        eff_desc = (description or "").strip()
        eff_state = "open"
        eff_labels = []
        eff_assignee = ""
        fetch_note = ""

        # Try live metadata hydration when URL matches a known provider
        cfg = self._raw_config()
        if parsed and not eff_title:
            try:
                if eff_provider == "github" and parsed.get("repo") and parsed.get("number"):
                    token = (cfg["github"].get("token") or os.environ.get("GITHUB_TOKEN") or "").strip()
                    hdrs = {"Authorization": f"Bearer {token}"} if token else {}
                    d = _http_json(f"https://api.github.com/repos/{parsed['repo']}/issues/{parsed['number']}", headers=hdrs, timeout=10)
                    eff_title = d.get("title") or eff_key
                    eff_desc = eff_desc or (d.get("body") or "")
                    eff_state = (d.get("state") or "open").lower()
                    eff_labels = [lb.get("name") for lb in (d.get("labels") or []) if isinstance(lb, dict) and lb.get("name")]
                    eff_assignee = ((d.get("assignee") or {}).get("login") or "")
                elif eff_provider == "gitlab" and parsed.get("repo") and parsed.get("number"):
                    token = (cfg["gitlab"].get("token") or os.environ.get("GITLAB_TOKEN") or "").strip()
                    if token:
                        host = parsed.get("host") or cfg["gitlab"].get("host") or "https://gitlab.com"
                        enc = urllib.parse.quote(parsed["repo"], safe="")
                        d = _http_json(f"{host}/api/v4/projects/{enc}/issues/{parsed['number']}", headers={"PRIVATE-TOKEN": token}, timeout=10)
                        eff_title = d.get("title") or eff_key
                        eff_desc = eff_desc or (d.get("description") or "")
                        eff_state = "open" if d.get("state") == "opened" else (d.get("state") or "open")
                        eff_labels = list(d.get("labels") or [])
                        eff_assignee = ((d.get("assignee") or {}).get("username") or "")
                elif eff_provider == "linear" and parsed.get("number"):
                    api_key = (cfg["linear"].get("api_key") or os.environ.get("LINEAR_API_KEY") or "").strip()
                    if api_key:
                        q = 'query($id: String!) { issue(id: $id) { identifier title description url state { name } assignee { name } labels { nodes { name } } } }'
                        d = _http_json("https://api.linear.app/graphql", method="POST", headers={"Authorization": api_key}, payload={"query": q, "variables": {"id": parsed["number"]}}, timeout=10)
                        nd = (d.get("data") or {}).get("issue") or {}
                        if nd:
                            eff_title = nd.get("title") or eff_key
                            eff_desc = eff_desc or (nd.get("description") or "")
                            eff_state = ((nd.get("state") or {}).get("name") or "open").lower()
                            eff_assignee = ((nd.get("assignee") or {}).get("name") or "")
                            eff_labels = [lb.get("name") for lb in (((nd.get("labels") or {}).get("nodes")) or []) if lb.get("name")]
                elif eff_provider == "jira" and parsed.get("number"):
                    email = (cfg["jira"].get("email") or "").strip()
                    token = (cfg["jira"].get("api_token") or "").strip()
                    if email and token:
                        host = parsed.get("host") or cfg["jira"].get("base_url") or ""
                        auth = base64.b64encode(f"{email}:{token}".encode("utf-8")).decode("ascii")
                        d = _http_json(f"{host}/rest/api/3/issue/{parsed['number']}", headers={"Authorization": f"Basic {auth}"}, timeout=10)
                        flds = d.get("fields") or {}
                        eff_title = flds.get("summary") or eff_key
                        eff_state = ((flds.get("status") or {}).get("name") or "open").lower()
                        eff_assignee = ((flds.get("assignee") or {}).get("displayName") or "")
                        eff_labels = list(flds.get("labels") or [])
            except Exception as exc:
                fetch_note = f"已按链接建卡（拉取远端详情失败：{str(exc)[:120]}）"

        item, created = self.store.upsert_issue({
            "provider": eff_provider,
            "external_id": (parsed.get("external_id") if parsed else "") or u or eff_key,
            "issue_key": eff_key or eff_title[:24],
            "repo": eff_repo,
            "title": eff_title or eff_key or "导入工单",
            "description": eff_desc,
            "url": u,
            "state": eff_state,
            "labels": eff_labels,
            "assignee": eff_assignee,
            "cwd": (cwd or "").strip(),
        })
        all_issues = self.store.list_issues(limit=120)
        self.broadcast({"type": "issues_updated", "issues": all_issues})
        return {"ok": True, "issue": item, "created": created, "note": fetch_note, "issues": all_issues}

    # ---------- One-Click Dispatch Issue -> Worktree + Agent Session ----------
    def dispatch_issue(self, issue_id, cli_type="agy", cwd="", model_id=None, thought_level="high", auto_worktree=True):
        issue = self.store.get_issue(issue_id)
        if not issue:
            raise ValueError("Issue not found")
        if self.orchestrator is None:
            raise RuntimeError("Orchestrator not attached")

        # Infer best repo cwd if not specified
        target_cwd = (cwd or issue.get("cwd") or "").strip()
        prefix = ""
        if not target_cwd:
            matched_cwd, prefix, _ = infer_todo_workspace(
                {
                    "title": f"{issue.get('repo') or ''} {issue.get('issue_key') or ''} {issue.get('title') or ''}",
                    "summary": issue.get("description") or "",
                    "cwd": "",
                    "project_prefix": issue.get("repo") or "",
                },
                self.store,
            )
            target_cwd = matched_cwd

        key = issue.get("issue_key") or issue["id"]
        prompt_lines = [
            f"请处理以下外部工单（{issue['provider'].upper()} · `{key}`）：",
            "",
            f"### {issue['title']}",
        ]
        if issue.get("url"):
            prompt_lines.append(f"- 工单链接：{issue['url']}")
        if issue.get("labels"):
            prompt_lines.append(f"- 标签：{', '.join(issue['labels'])}")
        if issue.get("description"):
            prompt_lines.append(f"\n#### 工单描述\n{issue['description'][:5000]}")
        prompt_lines.append(
            "\n请先分析需求与代码上下文，在当前隔离的 Git Worktree 分支中完成实现与必要测试验证，并给出清晰改动总结。"
        )
        full_prompt = "\n".join(prompt_lines)

        res = self.orchestrator.dispatch_task(
            prompt=full_prompt,
            title=f"[{key}] {issue['title']}"[:56],
            cli_type=cli_type or "agy",
            purpose="开发实现",
            project_prefix=prefix,
            cwd=target_cwd,
            model_id=model_id,
            thought_level=thought_level or "high",
            create_todo=True,
            auto_start=True,
            auto_worktree=bool(auto_worktree),
            issue_key=key,
        )
        conv = (res or {}).get("conversation")
        todo = (res or {}).get("todo")
        wt = (res or {}).get("worktree")

        updated = self.store.update_issue(
            issue_id,
            state="in_progress",
            linked_conv_id=conv["id"] if conv else "",
            linked_todo_id=todo["id"] if todo else "",
            worktree_path=wt["path"] if wt else (conv["cwd"] if conv else target_cwd),
            worktree_branch=wt["branch"] if wt else (conv.get("git_branch") if conv else ""),
            cwd=target_cwd,
        )
        all_issues = self.store.list_issues(limit=120)
        self.broadcast({"type": "issues_updated", "issues": all_issues})
        return {"ok": True, "issue": updated, "conversation": conv, "todo": todo, "worktree": wt}

    # ---------- Outbound Sync-Back (Post Comment / PR Link to Upstream Issue) ----------
    def post_comment_to_issue(self, issue_id, body="", close_issue=False):
        issue = self.store.get_issue(issue_id)
        if not issue:
            raise ValueError("Issue not found")

        text = (body or "").strip()
        if not text:
            # Build automatic progress summary from linked session / worktree
            parts = [f"🤖 **Miko Agent 进展同步**"]
            if issue.get("worktree_branch"):
                parts.append(f"- 开发分支：`{issue['worktree_branch']}`")
            if issue.get("pr_url"):
                parts.append(f"- PR / MR：{issue['pr_url']}")
            if issue.get("linked_conv_id"):
                conv = self.store.get_conversation(issue["linked_conv_id"])
                if conv and conv.get("last_summary"):
                    parts.append(f"\n#### 最新执行摘要\n{conv['last_summary'][:1200]}")
            text = "\n".join(parts)

        prov = (issue.get("provider") or "manual").lower()
        cfg = self._raw_config()
        parsed = parse_issue_url(issue.get("url") or "")
        remote_posted = False
        remote_note = ""

        if prov == "github" and parsed and parsed.get("repo") and parsed.get("number"):
            token = (cfg["github"].get("token") or os.environ.get("GITHUB_TOKEN") or "").strip()
            if token:
                _http_json(
                    f"https://api.github.com/repos/{parsed['repo']}/issues/{parsed['number']}/comments",
                    method="POST",
                    headers={"Authorization": f"Bearer {token}", "X-GitHub-Api-Version": "2022-11-28"},
                    payload={"body": text},
                )
                if close_issue:
                    _http_json(
                        f"https://api.github.com/repos/{parsed['repo']}/issues/{parsed['number']}",
                        method="PATCH",
                        headers={"Authorization": f"Bearer {token}", "X-GitHub-Api-Version": "2022-11-28"},
                        payload={"state": "closed"},
                    )
                remote_posted = True
            elif shutil.which("gh"):
                res = subprocess.run(
                    ["gh", "issue", "comment", str(parsed["number"]), "-R", parsed["repo"], "--body", text],
                    capture_output=True,
                    text=True,
                    timeout=20,
                )
                if res.returncode != 0:
                    raise RuntimeError((res.stderr or res.stdout or "gh issue comment failed").strip()[:260])
                if close_issue:
                    subprocess.run(["gh", "issue", "close", str(parsed["number"]), "-R", parsed["repo"]], capture_output=True, timeout=15)
                remote_posted = True
            else:
                raise RuntimeError("未配置 GitHub Token 且本机无可用 `gh` CLI")

        elif prov == "gitlab" and parsed and parsed.get("repo") and parsed.get("number"):
            token = (cfg["gitlab"].get("token") or os.environ.get("GITLAB_TOKEN") or "").strip()
            if not token:
                raise RuntimeError("未配置 GitLab Personal Access Token，无法回写评论")
            host = parsed.get("host") or cfg["gitlab"].get("host") or "https://gitlab.com"
            enc = urllib.parse.quote(parsed["repo"], safe="")
            _http_json(
                f"{host}/api/v4/projects/{enc}/issues/{parsed['number']}/notes",
                method="POST",
                headers={"PRIVATE-TOKEN": token},
                payload={"body": text},
            )
            if close_issue:
                _http_json(
                    f"{host}/api/v4/projects/{enc}/issues/{parsed['number']}",
                    method="PUT",
                    headers={"PRIVATE-TOKEN": token},
                    payload={"state_event": "close"},
                )
            remote_posted = True

        elif prov == "linear" and parsed and parsed.get("number"):
            api_key = (cfg["linear"].get("api_key") or os.environ.get("LINEAR_API_KEY") or "").strip()
            if not api_key:
                raise RuntimeError("未配置 Linear API Key，无法回写评论")
            q_id = 'query($id: String!) { issue(id: $id) { id } }'
            d = _http_json("https://api.linear.app/graphql", method="POST", headers={"Authorization": api_key}, payload={"query": q_id, "variables": {"id": parsed["number"]}})
            uuid_id = (((d.get("data") or {}).get("issue") or {}).get("id") or "")
            if not uuid_id:
                raise RuntimeError(f"Linear 未找到工单 {parsed['number']}")
            mut = 'mutation($issueId: String!, $body: String!) { commentCreate(input: { issueId: $issueId, body: $body }) { success } }'
            _http_json("https://api.linear.app/graphql", method="POST", headers={"Authorization": api_key}, payload={"query": mut, "variables": {"issueId": uuid_id, "body": text}})
            remote_posted = True

        elif prov == "jira" and parsed and parsed.get("number"):
            email = (cfg["jira"].get("email") or "").strip()
            token = (cfg["jira"].get("api_token") or "").strip()
            host = parsed.get("host") or cfg["jira"].get("base_url") or ""
            if not (host and email and token):
                raise RuntimeError("未配置完整的 Jira 凭证（URL / Email / Token）")
            auth = base64.b64encode(f"{email}:{token}".encode("utf-8")).decode("ascii")
            adf_body = {
                "type": "doc",
                "version": 1,
                "content": [{"type": "paragraph", "content": [{"type": "text", "text": text}]}],
            }
            _http_json(
                f"{host}/rest/api/3/issue/{parsed['number']}/comment",
                method="POST",
                headers={"Authorization": f"Basic {auth}"},
                payload={"body": adf_body},
            )
            remote_posted = True
        else:
            remote_note = "本地/手动绑定工单已更新状态（未配置远端 API 回写）"

        upd_fields = {
            "last_synced_at": time.time(),
            "synced_comments": int(issue.get("synced_comments") or 0) + (1 if remote_posted else 0),
        }
        if close_issue:
            upd_fields["state"] = "closed"
        updated = self.store.update_issue(issue_id, **upd_fields)
        all_issues = self.store.list_issues(limit=120)
        self.broadcast({"type": "issues_updated", "issues": all_issues})
        return {"ok": True, "remote_posted": remote_posted, "note": remote_note, "issue": updated, "comment": text}
