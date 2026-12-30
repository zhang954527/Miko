"""Automated verification suite for Miko open-source readiness, unified LocalWorker, CLI metadata, and i18n."""
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from miko.cli_registry import get_cli_profiles
from miko.config import get_config, set_cli_override
from miko.local_worker import LOCAL_NODE_ID, LocalWorker, is_local_node_id
from miko.store import Store
from miko.worker_hub import WorkerHub


class TestOpenSourceReadiness(unittest.TestCase):
    def test_zero_hardcoded_secrets_or_personal_paths(self):
        forbidden = re.compile(
            r"(?:/home/[a-zA-Z0-9._-]+/|/Users/[a-zA-Z0-9._-]+/|"
            r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|"
            r"\bsk-[A-Za-z0-9]{24,}\b|\bghp_[A-Za-z0-9]{20,}\b|"
            r"\b10\.\d{1,3}\.\d{1,3}\.\d{1,3}:\d{2,5}\b)"
        )
        violations = []
        for path in ROOT.rglob("*"):
            if not path.is_file():
                continue
            rel = str(path.relative_to(ROOT))
            if rel.startswith(".git/") or "__pycache__" in rel or rel.startswith("tests/") or rel.startswith("static/vendor/"):
                continue
            if path.suffix not in (".py", ".js", ".html", ".css", ".md", ".json", ".toml", ".yml", ".yaml", ".txt", ""):
                continue
            try:
                text = path.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            for idx, line in enumerate(text.splitlines(), 1):
                if forbidden.search(line):
                    violations.append(f"{rel}:{idx}: {line.strip()[:120]}")
        self.assertEqual(violations, [], "Found hardcoded secrets or personal paths:\n" + "\n".join(violations))

    def test_local_worker_unified_execution(self):
        lw = LocalWorker()
        self.assertTrue(is_local_node_id("local"))
        self.assertTrue(is_local_node_id("devbox-local"))
        self.assertFalse(is_local_node_id("node-abc123"))

        res_exec = lw.execute_job("exec", {"argv": [sys.executable, "-c", "print('miko-ok')"]})
        self.assertEqual(res_exec["status"], "done")
        self.assertEqual(res_exec["exit_code"], 0)
        self.assertIn("miko-ok", res_exec["stdout"])

        res_scan = lw.execute_job("rescan", {})
        self.assertEqual(res_scan["status"], "done")
        self.assertIn("tools", res_scan["extra"]["capabilities"])

    def test_worker_hub_local_dispatch_and_disable_flag(self):
        with tempfile.TemporaryDirectory() as td:
            db = pathlib.Path(td) / "test.db"
            todo_md = pathlib.Path(td) / "TODO.md"
            store = Store(db, todo_md_path=todo_md)
            hub = WorkerHub(store, lambda ev: None)

            set_cli_override("local_worker_enabled", True)
            nodes = hub.list_nodes()
            self.assertTrue(any(n["id"] == LOCAL_NODE_ID and n["is_local"] for n in nodes))
            job = hub.dispatch_job("local", "exec", {"argv": [sys.executable, "-c", "print('hub-local-ok')"]}, wait=True)
            self.assertEqual(job["status"], "done")
            self.assertIn("hub-local-ok", job["stdout"])

            # Pure cloud Hub mode (--no-local-worker)
            set_cli_override("local_worker_enabled", False)
            try:
                nodes_off = hub.list_nodes()
                self.assertFalse(any(n.get("is_local") for n in nodes_off))
                with self.assertRaises(RuntimeError):
                    hub.dispatch_job("local", "exec", {"argv": ["echo", "hi"]}, wait=True)
            finally:
                set_cli_override("local_worker_enabled", True)

    def test_cli_official_vs_unofficial_brand_metadata(self):
        profs = get_cli_profiles(allow_probe=False)
        self.assertTrue(profs["agy"]["is_official"])
        self.assertEqual(profs["agy"]["brand_family"], "agy")
        self.assertFalse(profs["agy-ark"]["is_official"])
        self.assertEqual(profs["agy-ark"]["brand_family"], "agy")

        self.assertTrue(profs["codex"]["is_official"])
        self.assertEqual(profs["codex"]["brand_family"], "codex")
        self.assertFalse(profs["codex-ark"]["is_official"])
        self.assertEqual(profs["codex-ark"]["brand_family"], "codex")

        self.assertTrue(profs["claude"]["is_official"])
        self.assertEqual(profs["claude"]["brand_family"], "claude")

    def test_i18n_seven_languages_complete(self):
        script = (
            "const fs=require('fs'); global.window={}; global.document={documentElement:{lang:''},querySelectorAll:()=>[]};"
            "eval(fs.readFileSync('static/i18n.js','utf8'));"
            "const langs = window.MikoI18n.SUPPORTED_LANGS.map(x=>x.code);"
            "console.log(JSON.stringify(langs));"
            "for (const l of langs) {"
            "  window.MikoI18n.setLang(l, false);"
            "  const v = window.MikoI18n.t('settings.appearance.logos_section', '');"
            "  if (!v) throw new Error('Missing key for ' + l);"
            "}"
        )
        res = subprocess.run(["node", "-e", script], cwd=str(ROOT), capture_output=True, text=True, check=True)
        for code in ("en", "zh-CN", "ja", "ko", "fr", "pt-BR", "es", "de"):
            self.assertIn(code, res.stdout)

    def test_official_svg_assets_exist(self):
        for rel in (
            "static/logo-gemini.svg",
            "static/logo-gemini-ark.svg",
            "static/logos/codex-official.svg",
            "static/logos/codex-unofficial.svg",
            "static/logos/claude-official.svg",
            "static/logos/claude-unofficial.svg",
            "static/logos/custom-cli.svg",
        ):
            p = ROOT / rel
            self.assertTrue(p.is_file() and p.stat().st_size > 100, f"Missing/empty SVG: {rel}")


if __name__ == "__main__":
    unittest.main()
