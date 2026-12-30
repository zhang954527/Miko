"""Proactive Radar Daemon:
Monitors arXiv papers, GitHub open-source repositories, and Hacker News / open-question progress.
Before pushing to the user, it deeply reads the FULL paper text (arXiv HTML / ar5iv) or
FULL GitHub repository (README + directory tree + latest releases & commits) and summarizes
each discovery into <= 3 crisp sentences covering:
  1) 科学/核心问题 (Core problem)
  2) 创新点 (Key innovation)
  3) 亮点/价值 (Highlight / takeaway)
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser
import json
import logging
import os
import pathlib
import re
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zlib

from miko.config import get_http_proxy
from miko.llm_provider import generate_text as llm_generate_text

LOG = logging.getLogger("personal-agent.radar")

_ARXIV_ID_RE = re.compile(r"arxiv\.org/(?:abs|pdf|html)/([0-9]{4}\.[0-9]{4,5}(?:v\d+)?|[a-z\-]+/[0-9]{7}(?:v\d+)?)", re.IGNORECASE)
_GITHUB_REPO_RE = re.compile(r"github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)", re.IGNORECASE)


class _ReadableTextExtractor(HTMLParser):
    """Lightweight stdlib HTML -> readable text extractor stripping scripts, styles, nav, and math clutter."""

    SKIP_TAGS = {"script", "style", "noscript", "svg", "nav", "header", "footer", "aside", "button", "form"}
    BLOCK_TAGS = {"p", "h1", "h2", "h3", "h4", "h5", "li", "section", "article", "div", "br", "tr"}

    def __init__(self, max_chars=24000):
        super().__init__(convert_charrefs=True)
        self._skip_depth = 0
        self._parts = []
        self._total = 0
        self._max_chars = max_chars

    def handle_starttag(self, tag, attrs):
        t = tag.lower()
        if t in self.SKIP_TAGS:
            self._skip_depth += 1
        elif self._skip_depth == 0 and t in self.BLOCK_TAGS:
            self._parts.append("\n")

    def handle_endtag(self, tag):
        t = tag.lower()
        if t in self.SKIP_TAGS and self._skip_depth > 0:
            self._skip_depth -= 1

    def handle_data(self, data):
        if self._skip_depth > 0 or self._total >= self._max_chars:
            return
        txt = " ".join(data.split())
        if not txt:
            return
        self._parts.append(txt + " ")
        self._total += len(txt) + 1

    def get_text(self):
        raw = "".join(self._parts)
        lines = [ln.strip() for ln in raw.splitlines() if ln.strip()]
        return "\n".join(lines)


def _html_to_text(html_str, max_chars=24000):
    parser = _ReadableTextExtractor(max_chars=max_chars)
    try:
        parser.feed(html_str)
        parser.close()
    except Exception:
        pass
    return parser.get_text()


def _http_get_text(url, headers=None, timeout=10, max_bytes=450_000, allow_proxy_fallback=True):
    hdrs = {
        "User-Agent": "PersonalAgentStudio/1.0 (DOT-Radar)",
        "Accept-Encoding": "gzip",
    }
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, headers=hdrs)
    env_proxy = os.environ.get("https_proxy") or os.environ.get("HTTPS_PROXY") or os.environ.get("http_proxy")
    cfg_proxy = get_http_proxy()
    if env_proxy:
        proxies_to_try = [None]
    elif cfg_proxy and allow_proxy_fallback:
        proxies_to_try = [{"http": cfg_proxy, "https": cfg_proxy}, None]
    elif cfg_proxy:
        proxies_to_try = [{"http": cfg_proxy, "https": cfg_proxy}]
    else:
        proxies_to_try = [None]
    last_exc = None
    for proxy_cfg in proxies_to_try:
        try:
            opener = (
                urllib.request.build_opener(urllib.request.ProxyHandler(proxy_cfg))
                if proxy_cfg is not None
                else urllib.request.build_opener()
            )
            deadline = time.monotonic() + max(3.0, float(timeout))
            with opener.open(req, timeout=timeout) as resp:
                is_gzip = "gzip" in (resp.headers.get("Content-Encoding") or "").lower()
                chunks = []
                total = 0
                raw_limit = max_bytes if not is_gzip else max_bytes
                while total < raw_limit:
                    rem = deadline - time.monotonic()
                    if rem <= 0:
                        break
                    chunk = resp.read(min(32768, raw_limit - total))
                    if not chunk:
                        break
                    chunks.append(chunk)
                    total += len(chunk)
                raw = b"".join(chunks)
                if is_gzip and raw:
                    try:
                        raw = zlib.decompress(raw, 16 + zlib.MAX_WBITS)
                    except zlib.error:
                        # Handle partial gzip stream cleanly when stopped at max_bytes or deadline
                        dec = zlib.decompressobj(16 + zlib.MAX_WBITS)
                        raw = dec.decompress(raw)
                return raw[:max_bytes].decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            last_exc = exc
            if exc.code in (400, 401, 403, 404, 410, 422, 429):
                break
            continue
        except Exception as exc:
            last_exc = exc
            continue
    raise last_exc or RuntimeError(f"Failed to fetch {url}")


def _extract_arxiv_id(url):
    m = _ARXIV_ID_RE.search(url or "")
    if not m:
        return ""
    return m.group(1).rstrip(".")


def _extract_github_repo(url):
    m = _GITHUB_REPO_RE.search(url or "")
    if not m:
        return ""
    owner, repo = m.group(1), m.group(2)
    if repo.endswith(".git"):
        repo = repo[:-4]
    if owner.lower() in ("topics", "search", "explore", "trending", "features", "orgs", "marketplace"):
        return ""
    return f"{owner}/{repo}"


def _sample_head_and_tail(text, head_chars=7000, tail_chars=3000):
    text = (text or "").strip()
    if len(text) <= head_chars + tail_chars + 200:
        return text
    return text[:head_chars] + "\n\n[...中段略...]\n\n" + text[-tail_chars:]


def _read_arxiv_full_paper(arxiv_id, fallback_abstract=""):
    """Fetch full arXiv paper text from arXiv HTML (or ar5iv HTML fallback), plus any linked GitHub README."""
    paper_body = ""
    depth_label = "摘要+元信息"
    for html_url, tout in (
        (f"https://arxiv.org/html/{arxiv_id}", 9),
        (f"https://ar5iv.labs.arxiv.org/html/{arxiv_id}", 6),
    ):
        try:
            html = _http_get_text(html_url, timeout=tout, max_bytes=900_000, allow_proxy_fallback=False)
            if html and len(html) > 2500 and "No HTML for" not in html[:2500]:
                extracted = _html_to_text(html, max_chars=26000)
                if len(extracted) > 1200:
                    paper_body = _sample_head_and_tail(extracted, head_chars=7200, tail_chars=3000)
                    depth_label = "论文原文精读"
                    break
        except Exception:
            continue

    # If the abstract or paper mentions a GitHub repo, pull a quick README excerpt for code/engineering highlights
    gh_excerpt = ""
    gh_repo = _extract_github_repo(fallback_abstract) or _extract_github_repo(paper_body[:4000])
    if gh_repo:
        for gh_readme_url, gh_hdrs in (
            (f"https://raw.githubusercontent.com/{gh_repo}/HEAD/README.md", None),
            (f"https://api.github.com/repos/{gh_repo}/readme", {"Accept": "application/vnd.github.raw+json"}),
        ):
            try:
                readme = _http_get_text(gh_readme_url, headers=gh_hdrs, timeout=6, max_bytes=200_000)
                if readme and len(readme.strip()) > 100:
                    gh_excerpt = f"\n\n[关联开源仓库 {gh_repo} README 节选]\n{readme.strip()[:1800]}"
                    if depth_label == "论文原文精读":
                        depth_label = "论文原文+代码精读"
                    else:
                        depth_label = "摘要+代码仓库精读"
                    break
            except Exception:
                continue

    if paper_body:
        return f"[arXiv 原文节选 ({arxiv_id})]\n{paper_body}{gh_excerpt}", depth_label
    return f"[arXiv 完整摘要 ({arxiv_id})]\n{fallback_abstract}{gh_excerpt}", depth_label


def _read_github_repo_deep(full_name, fallback_desc=""):
    """Fetch GitHub repository README, manifest/stack files, releases, and commits (rate-limit-resilient)."""
    gh_headers = {"Accept": "application/vnd.github+json"}
    sections = []
    if fallback_desc:
        sections.append(f"[仓库简介]\n{fallback_desc}")

    # 1. Full README via raw.githubusercontent.com first (zero API rate limit!), fallback to REST API
    readme_text = ""
    for readme_url, hdrs in (
        (f"https://raw.githubusercontent.com/{full_name}/HEAD/README.md", None),
        (f"https://raw.githubusercontent.com/{full_name}/HEAD/readme.md", None),
        (f"https://api.github.com/repos/{full_name}/readme", {"Accept": "application/vnd.github.raw+json"}),
    ):
        try:
            txt = _http_get_text(readme_url, headers=hdrs, timeout=8, max_bytes=250_000)
            if txt and len(txt.strip()) > 40:
                readme_text = txt
                break
        except Exception:
            continue
    if readme_text:
        sections.append(f"[README 核心内容]\n{readme_text.strip()[:6200]}")

    # 2. Best-effort manifest / architecture probe via raw.githubusercontent.com (zero API rate limit)
    manifests = []
    for fname in ("package.json", "pyproject.toml", "Cargo.toml", "go.mod"):
        try:
            mtxt = _http_get_text(
                f"https://raw.githubusercontent.com/{full_name}/HEAD/{fname}",
                timeout=4,
                max_bytes=40_000,
                allow_proxy_fallback=False,
            )
            if mtxt and len(mtxt.strip()) > 20:
                manifests.append(f"({fname})\n{mtxt.strip()[:1200]}")
                break
        except Exception:
            continue
    if manifests:
        sections.append("[核心工程配置 / 依赖]\n" + "\n".join(manifests))

    # 3. Top-level directory / code structure (REST API, best effort)
    try:
        raw_tree = _http_get_text(
            f"https://api.github.com/repos/{full_name}/contents",
            headers=gh_headers,
            timeout=4,
            allow_proxy_fallback=False,
        )
        entries = json.loads(raw_tree)
        if isinstance(entries, list):
            names = [f"{e.get('name')}{'/' if e.get('type') == 'dir' else ''}" for e in entries[:40] if isinstance(e, dict)]
            if names:
                sections.append("[仓库顶层目录结构]\n" + ", ".join(names))
    except Exception:
        pass

    # 4. Latest releases via Atom feed first (zero API rate limit!), fallback to REST API
    rel_lines = []
    try:
        atom_xml = _http_get_text(
            f"https://github.com/{full_name}/releases.atom",
            timeout=5,
            max_bytes=120_000,
            allow_proxy_fallback=False,
        )
        root = ET.fromstring(atom_xml)
        ns = {"a": "http://www.w3.org/2005/Atom"}
        for entry in root.findall("a:entry", ns)[:2]:
            title = (entry.findtext("a:title", "", ns) or "").strip()
            updated = (entry.findtext("a:updated", "", ns) or "")[:10]
            content_html = entry.findtext("a:content", "", ns) or ""
            body = _html_to_text(content_html, max_chars=900)[:600]
            if title:
                rel_lines.append(f"- {title} ({updated}): {body}")
    except Exception:
        pass
    if rel_lines:
        sections.append("[最新 Release 说明]\n" + "\n".join(rel_lines))

    # 5. Recent commits (REST API best effort)
    try:
        raw_commits = _http_get_text(
            f"https://api.github.com/repos/{full_name}/commits?per_page=6",
            headers=gh_headers,
            timeout=4,
            allow_proxy_fallback=False,
        )
        commits = json.loads(raw_commits)
        if isinstance(commits, list) and commits:
            c_lines = []
            for c in commits[:6]:
                msg = ((c.get("commit") or {}).get("message") or "").splitlines()[0].strip()[:140]
                date = (((c.get("commit") or {}).get("author") or {}).get("date") or "")[:10]
                if msg:
                    c_lines.append(f"- ({date}) {msg}")
            if c_lines:
                sections.append("[最近代码提交]\n" + "\n".join(c_lines))
    except Exception:
        pass

    depth_label = "源码仓库精读" if len(sections) >= 2 else "仓库简介"
    return "\n\n".join(sections), depth_label


def _read_web_and_hn_deep(item):
    """Deep reader for HN stories or general web articles; auto-delegates arXiv & GitHub links."""
    url = item.get("url") or ""
    arxiv_id = _extract_arxiv_id(url)
    if arxiv_id:
        return _read_arxiv_full_paper(arxiv_id, item.get("raw_abstract") or item.get("summary") or "")
    gh_repo = _extract_github_repo(url)
    if gh_repo:
        return _read_github_repo_deep(gh_repo, item.get("summary") or "")

    sections = []
    depth_label = "元信息"
    if url and url.startswith("http") and "news.ycombinator.com/item" not in url:
        try:
            html = _http_get_text(url, timeout=10, max_bytes=600_000)
            txt = _html_to_text(html, max_chars=12000)
            if len(txt) > 250:
                sections.append(f"[原文内容节选]\n{_sample_head_and_tail(txt, 4500, 1500)}")
                depth_label = "原文精读"
        except Exception:
            pass

    hn_oid = item.get("hn_oid") or ""
    if hn_oid:
        try:
            raw = _http_get_text(f"https://hn.algolia.com/api/v1/items/{hn_oid}", timeout=8)
            obj = json.loads(raw)
            children = obj.get("children") or []
            comments = []
            for ch in children[:5]:
                ct = _html_to_text(ch.get("text") or "", max_chars=600).strip()
                if len(ct) > 30:
                    comments.append(f"- {ct[:350]}")
            if comments:
                sections.append("[HN 核心技术讨论]\n" + "\n".join(comments))
                depth_label = "原文+讨论精读" if depth_label == "原文精读" else "HN讨论精读"
        except Exception:
            pass

    if not sections:
        sections.append(item.get("summary") or item.get("title") or "")
    return "\n\n".join(sections), depth_label


def _fetch_deep_source(item):
    kind = item.get("kind") or ""
    url = item.get("url") or ""
    if kind == "arxiv" or _extract_arxiv_id(url):
        aid = _extract_arxiv_id(url)
        if aid:
            return _read_arxiv_full_paper(aid, item.get("raw_abstract") or item.get("summary") or "")
    if kind == "github" or _extract_github_repo(url):
        repo = item.get("full_name") or _extract_github_repo(url)
        if repo:
            return _read_github_repo_deep(repo, item.get("summary") or "")
    return _read_web_and_hn_deep(item)


def _normalize_three_bullets(text):
    """Normalize summary into at most 3 crisp Markdown bullet points (`- ...`)."""
    s = (text or "").strip()
    s = re.sub(r"^```[a-zA-Z]*\s*|\s*```$", "", s).strip()
    raw_lines = [ln.strip() for ln in s.splitlines() if ln.strip()]
    bullets = []
    for ln in raw_lines:
        clean = re.sub(r"^(?:[\-\*\•]|\d+[\.\)])\s*", "", ln).strip()
        if not clean:
            continue
        bullets.append(clean)
    # If model returned a single paragraph with multiple sentences, split into up to 3 bullets
    if len(bullets) <= 1 and bullets:
        sents = [x.strip() for x in re.findall(r"[^。！？!?]+[。！？!?]?", bullets[0]) if x.strip()]
        if len(sents) >= 2:
            bullets = sents
    bullets = bullets[:3]
    out = []
    for b in bullets:
        if b and b[-1] not in "。！？!?.":
            b += "。"
        out.append(f"- {b}")
    return "\n".join(out)


def _call_local_llm_summary(item, deep_text, read_depth):
    """Call configured universal LLM provider (OpenAI / Anthropic / Gemini / Ollama) to produce 3 concise bullets."""
    prompt = (
        "你是一位顶级 AI / 系统研究员。请基于下面已抓取的**论文原文 / 开源仓库源码与提交记录**，用中文给用户输出极高信息密度的精读总结：\n"
        "严格要求：\n"
        "1. 必须严格输出 **3 条 Markdown 无序列表**（每条占一行，以 `- ` 开头，不要连成一大段）：\n"
        "   - **科学/工程问题**：一句话直击痛点或核心问题。\n"
        "   - **核心创新**：一句话提炼原文方法、架构或代码实现上的关键创新。\n"
        "   - **关键亮点**：一句话给出最突出的实验结果、实测指标或最新功能进展。\n"
        "2. 每条严格 1 句话（每条约 25~55 字），总计 3 条，不要写套话，不要照抄英文摘要，要提炼原文/源码里的真实干货。\n"
        "3. 直接输出这 3 行 `- **...**：...`，不要任何多余开场白或代码块。\n\n"
        f"标题：{item.get('title')}\n"
        f"来源：{item.get('source')}\n"
        f"精读深度：{read_depth}\n"
        f"链接：{item.get('url')}\n\n"
        f"--- 原文 / 仓库抓取内容 ---\n"
        f"{(deep_text or '')[:11000]}"
    )

    try:
        answer = llm_generate_text(prompt, temperature=0.25, max_tokens=1024, timeout=28.0)
        if answer:
            return _normalize_three_bullets(answer)
    except Exception as exc:
        LOG.warning("Radar summarizer failed for %s: %s", item.get("title", "")[:40], exc)
    return ""


def enrich_item_with_deep_summary(item):
    """Fetch full paper / repo contents and generate 3 concise Markdown bullet points."""
    t0 = time.time()
    deep_text, read_depth = _fetch_deep_source(item)
    deep_summary = _call_local_llm_summary(item, deep_text, read_depth)
    if not deep_summary:
        # Graceful fallback if local LLM proxy is temporarily unreachable
        fallback = (item.get("raw_abstract") or item.get("summary") or "").strip()
        deep_summary = _normalize_three_bullets(fallback[:220])
    LOG.info(
        "Radar deep-read [%s] %s in %.1fs (%d chars -> %d chars)",
        read_depth,
        (item.get("title") or "")[:48],
        time.time() - t0,
        len(deep_text),
        len(deep_summary),
    )
    enriched = dict(item)
    enriched["read_depth"] = read_depth
    enriched["deep_summary"] = deep_summary
    enriched["summary"] = f"[{read_depth}]\n{deep_summary}"
    return enriched


def _simplify_arxiv_query_for_web(query):
    """Turn arXiv API boolean syntax like `cat:cs.AI AND (all:"multi-agent" OR all:"coding agent")` into clean search keywords."""
    s = re.sub(r"\b(?:cat|all|ti|au|abs):[^\s\)\(]+", lambda m: "" if m.group(0).startswith("cat:") else m.group(0).split(":", 1)[1], query or "")
    s = re.sub(r"\b(?:AND|OR|ANDNOT)\b", " ", s)
    s = s.replace('"', " ").replace("(", " ").replace(")", " ")
    s = " ".join(s.split())
    return s or (query or "agent")


def _fetch_arxiv_via_web_search(query, max_results=3):
    """Fast fallback using arxiv.org/search/ when export.arxiv.org API times out."""
    clean_q = _simplify_arxiv_query_for_web(query)
    url = (
        "https://arxiv.org/search/?"
        + urllib.parse.urlencode(
            {"query": clean_q, "searchtype": "all", "order": "-announced_date_first", "size": "25"}
        )
    )
    html = _http_get_text(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=12, max_bytes=300_000)
    blocks = re.split(r'<li class="arxiv-result">', html)[1:]
    items = []
    for blk in blocks:
        m_id = re.search(r'href="(https?://arxiv\.org/abs/[0-9]{4}\.[0-9]{4,5})"', blk)
        if not m_id:
            continue
        paper_url = m_id.group(1)
        m_title = re.search(r'<p class="title[^"]*">([\s\S]*?)</p>', blk)
        title = " ".join(_html_to_text(m_title.group(1), max_chars=500).split()) if m_title else ""
        m_abs = re.search(r'<span class="abstract-full[^"]*">([\s\S]*?)</span>', blk)
        if not m_abs:
            m_abs = re.search(r'<span class="abstract-short[^"]*">([\s\S]*?)</span>', blk)
        full_abs = " ".join(_html_to_text(m_abs.group(1), max_chars=4000).split()) if m_abs else ""
        full_abs = re.sub(r"\s*△\s*Less\s*$", "", full_abs).strip()
        m_date = re.search(r"Submitted\s+([^;<]+)", blk)
        date_str = m_date.group(1).strip()[:20] if m_date else ""
        authors = re.findall(r'<a href="/search/\?searchtype=author[^"]*">([^<]+)</a>', blk)[:3]
        if paper_url and title:
            items.append(
                {
                    "key": f"arxiv:{paper_url}",
                    "title": title,
                    "url": paper_url,
                    "source": "arXiv" + (f" · {date_str}" if date_str else "") + (f" · {', '.join(authors)}" if authors else ""),
                    "summary": full_abs[:260],
                    "raw_abstract": full_abs,
                }
            )
            if len(items) >= max_results:
                break
    return items


def fetch_arxiv(query, max_results=3):
    q = urllib.parse.quote(query)
    url = f"https://export.arxiv.org/api/query?search_query={q}&sortBy=submittedDate&sortOrder=descending&max_results={max_results}"
    try:
        xml_text = _http_get_text(url, timeout=4, allow_proxy_fallback=False)
        root = ET.fromstring(xml_text)
        ns = {"a": "http://www.w3.org/2005/Atom"}
        items = []
        for entry in root.findall("a:entry", ns):
            eid = (entry.findtext("a:id", "", ns) or "").strip()
            title = " ".join((entry.findtext("a:title", "", ns) or "").split())
            full_abstract = " ".join((entry.findtext("a:summary", "", ns) or "").split())
            published = (entry.findtext("a:published", "", ns) or "")[:10]
            authors = [
                (a.findtext("a:name", "", ns) or "").strip()
                for a in entry.findall("a:author", ns)[:3]
            ]
            if eid and title:
                items.append(
                    {
                        "key": f"arxiv:{eid}",
                        "title": title,
                        "url": eid,
                        "source": f"arXiv · {published}" + (f" · {', '.join(authors)}" if authors else ""),
                        "summary": full_abstract[:260],
                        "raw_abstract": full_abstract,
                    }
                )
        if items:
            return items
    except Exception as exc:
        LOG.info("export.arxiv.org API unavailable (%s), falling back to arxiv.org web search", exc)
    return _fetch_arxiv_via_web_search(query, max_results=max_results)


def _fetch_github_via_web_json(query, max_results=3):
    """Rate-limit-free GitHub repository search via github.com/search JSON endpoint."""
    url = (
        "https://github.com/search?"
        + urllib.parse.urlencode({"q": query, "type": "repositories", "s": "updated", "o": "desc"})
    )
    raw = _http_get_text(url, headers={"Accept": "application/json", "User-Agent": "Mozilla/5.0"}, timeout=10)
    data = json.loads(raw)
    payload = data.get("payload") or {}
    results = (payload.get("blackbirdSearchRoute") or {}).get("results") or payload.get("results") or []
    items = []
    for r in results[:max_results]:
        raw_name = r.get("hl_name") or ""
        full_name = re.sub(r"<[^>]+>", "", raw_name).strip()
        if not full_name:
            continue
        stars = r.get("followers", 0)
        lang = r.get("language") or ""
        desc = re.sub(r"<[^>]+>", "", r.get("hl_trunc_description") or "").strip()[:400]
        pushed = ""
        repo_meta = (r.get("repo") or {}).get("repository") or {}
        if repo_meta.get("updated_at"):
            pushed = str(repo_meta["updated_at"])[:10]
        lang_part = f" · {lang}" if lang else ""
        upd_part = f" · updated {pushed}" if pushed else ""
        items.append(
            {
                "key": f"gh:{full_name}:{pushed or 'web'}",
                "full_name": full_name,
                "title": f"{full_name} (★{stars})",
                "url": f"https://github.com/{full_name}",
                "source": f"GitHub{lang_part}{upd_part}",
                "summary": desc or "No description",
            }
        )
    return items


def fetch_github(query, max_results=3):
    # Prefer rate-limit-free github.com/search JSON first, fallback to REST API
    try:
        items = _fetch_github_via_web_json(query, max_results=max_results)
        if items:
            return items
    except Exception as exc:
        LOG.info("github.com web search failed (%s), falling back to api.github.com", exc)
    q = urllib.parse.quote(query)
    url = f"https://api.github.com/search/repositories?q={q}&sort=updated&order=desc&per_page={max_results}"
    raw = _http_get_text(url, headers={"Accept": "application/vnd.github+json"}, timeout=8)
    data = json.loads(raw)
    items = []
    for repo in (data.get("items") or [])[:max_results]:
        full_name = repo.get("full_name") or ""
        pushed = (repo.get("pushed_at") or "")[:10]
        stars = repo.get("stargazers_count", 0)
        lang = repo.get("language") or ""
        desc = (repo.get("description") or "").strip()[:400]
        html_url = repo.get("html_url") or ""
        if full_name:
            lang_part = f" · {lang}" if lang else ""
            items.append(
                {
                    "key": f"gh:{full_name}:{pushed}",
                    "full_name": full_name,
                    "title": f"{full_name} (★{stars})",
                    "url": html_url,
                    "source": f"GitHub{lang_part} · updated {pushed}",
                    "summary": desc or "No description",
                }
            )
    return items


def fetch_hn(query, max_results=3):
    q = urllib.parse.quote(query)
    url = f"https://hn.algolia.com/api/v1/search_by_date?query={q}&tags=story&hitsPerPage={max_results}"
    raw = _http_get_text(url, timeout=12)
    data = json.loads(raw)
    items = []
    for hit in (data.get("hits") or [])[:max_results]:
        oid = hit.get("objectID") or ""
        title = (hit.get("title") or "").strip()
        link = hit.get("url") or f"https://news.ycombinator.com/item?id={oid}"
        pts = hit.get("points") or 0
        created = (hit.get("created_at") or "")[:10]
        if oid and title:
            items.append(
                {
                    "key": f"hn:{oid}",
                    "hn_oid": oid,
                    "title": title,
                    "url": link,
                    "source": f"Hacker News · {created} · {pts} pts",
                    "summary": f"HN discussion: https://news.ycombinator.com/item?id={oid}",
                }
            )
    return items


class ProactiveRadar:
    def __init__(self, store, orchestrator, broadcast_fn):
        self.store = store
        self.orchestrator = orchestrator
        self.broadcast = broadcast_fn
        self._stop = threading.Event()
        self._checking = threading.Lock()
        self._thread = None

    def start(self):
        if self._thread and self._thread.is_alive():
            return
        self._stop.clear()
        self._thread = threading.Thread(target=self._loop, daemon=True, name="proactive-radar")
        self._thread.start()

    def stop(self):
        self._stop.set()

    def _loop(self):
        # Gentle background loop: check every 5 minutes if any watch is due
        while not self._stop.wait(timeout=300):
            try:
                self.check_due_watches()
            except Exception:
                LOG.exception("Background radar loop failed")

    def check_due_watches(self):
        now = time.time()
        watches = self.store.list_watches()
        due = [
            w for w in watches
            if w["enabled"] and (now - float(w.get("last_checked_at") or 0)) >= max(300, int(w.get("interval_min") or 120) * 60)
        ]
        if due:
            return self.run_check(watches=due, speak=True)
        return {"checked": 0, "newItems": []}

    def check_now(self, watch_id=None, speak=True):
        watches = self.store.list_watches()
        if watch_id:
            watches = [w for w in watches if w["id"] == watch_id]
        else:
            watches = [w for w in watches if w["enabled"]]
        return self.run_check(watches=watches, speak=speak)

    def run_check(self, watches, speak=True):
        if not self._checking.acquire(blocking=False):
            self.broadcast({"type": "radar_check_done", "checked": 0, "newCount": 0, "busy": True})
            return {"checked": 0, "newItems": [], "busy": True}
        raw_new = []
        errors = []
        try:
            for w in watches:
                kind = w.get("kind") or "arxiv"
                query = w.get("query") or w.get("topic") or ""
                fetched = []
                try:
                    if kind == "arxiv":
                        fetched = fetch_arxiv(query, max_results=3)
                    elif kind == "github":
                        fetched = fetch_github(query, max_results=3)
                    elif kind == "hn":
                        fetched = fetch_hn(query, max_results=3)
                    else:
                        fetched = fetch_hn(query, max_results=2) + fetch_arxiv(f"all:{query}", max_results=2)
                except Exception as exc:
                    errors.append({"watch": w["topic"], "error": str(exc)})
                    LOG.warning("Radar fetch failed for %s (%s): %s", w["topic"], kind, exc)

                now = time.time()
                hits_for_watch = []
                for it in fetched:
                    if not self.store.is_radar_seen(it["key"]):
                        hits_for_watch.append({**it, "watch_id": w["id"], "topic": w["topic"], "kind": kind})
                self.store.update_watch(
                    w["id"],
                    last_checked_at=now,
                    last_hit_at=now if hits_for_watch else w.get("last_hit_at", 0),
                )
                raw_new.extend(hits_for_watch)

            # Deeply read full paper / GitHub repo & summarize (<=3 sentences each) in parallel BEFORE pushing!
            enriched_findings = []
            if raw_new:
                to_process = raw_new[:8]
                results_by_idx = {}
                with ThreadPoolExecutor(max_workers=min(4, len(to_process))) as pool:
                    fut_map = {pool.submit(enrich_item_with_deep_summary, it): idx for idx, it in enumerate(to_process)}
                    for fut in as_completed(fut_map):
                        idx = fut_map[fut]
                        try:
                            results_by_idx[idx] = fut.result()
                        except Exception as exc:
                            LOG.warning("Deep summarize failed for item %d: %s", idx, exc)
                            results_by_idx[idx] = to_process[idx]

                for idx in range(len(to_process)):
                    it = results_by_idx[idx]
                    self.store.mark_radar_seen(
                        it["key"], it["watch_id"], it["title"], it["url"], it["source"], it["summary"]
                    )
                    enriched_findings.append(it)

                # Mark any overflow items beyond top 8 as seen too so they don't loop forever
                for it in raw_new[8:]:
                    self.store.mark_radar_seen(
                        it["key"], it["watch_id"], it["title"], it["url"], it["source"], it["summary"]
                    )

            if enriched_findings and speak:
                lines = [
                    f"我刚巡检了你关注的雷达主题，已精读原文与代码仓库并完成总结（共 **{len(enriched_findings)} 条新进展**）：\n"
                ]
                for idx, it in enumerate(enriched_findings, 1):
                    depth = it.get("read_depth") or "精读"
                    summary_txt = it.get("deep_summary") or it.get("summary") or ""
                    lines.append(f"{idx}. **[{it['topic']}]** [{it['title']}]({it['url']})")
                    lines.append(f"   - `{it['source']}` · `{depth}`")
                    if summary_txt:
                        for bline in str(summary_txt).splitlines():
                            bline = bline.strip()
                            if not bline:
                                continue
                            if bline.startswith("- ") or bline.startswith("* "):
                                lines.append(f"   {bline}")
                            else:
                                lines.append(f"   - {bline}")
                lines.append("\n如需对某条做进一步代码复现或深度拆解，直接回复编号即可派发独立 `调研分析` Session。")
                self.orchestrator.speak_proactively(
                    kind="radar",
                    title=f"情报雷达精读总结（{len(enriched_findings)} 条新动态）",
                    markdown_text="\n".join(lines),
                    meta={"items": enriched_findings},
                )

            if hasattr(self.orchestrator, "invalidate_world_state"):
                self.orchestrator.invalidate_world_state()
            self.broadcast({"type": "radar_updated", "watches": self.store.list_watches(), "recent": self.store.list_radar_recent(30)})
            self.broadcast({"type": "radar_check_done", "checked": len(watches), "newCount": len(enriched_findings), "errors": errors})
            return {"checked": len(watches), "newItems": enriched_findings, "errors": errors}
        finally:
            self._checking.release()
