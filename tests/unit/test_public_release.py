"""Public-release static boundary checks (no compiler required)."""
import unittest
import json
import re
import tomllib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]

class ReleaseBoundaryTests(unittest.TestCase):
    def test_private_sources_not_shipped(self):
        for name in ('migration', 'target', 'wasm-cache', 'tests/fixtures', 'adapters/juce/patches'):
            self.assertFalse((ROOT/name).exists(), name)
    def test_host_is_offline_and_independent(self):
        host=(ROOT/'crates/wyldtone-wap-host/src/main.rs').read_text()
        self.assertIn('--test-tone',host)
        self.assertIn('--wav',host)
        self.assertIn('--out',host)
        self.assertNotIn('audio_engine::',host)
    def test_required_release_docs(self):
        for path in ('LICENSE','NOTICE','THIRD-PARTY-NOTICES.md','SECURITY.md',
                    'docs/juce-licensing.md','docs/wap-format.md','docs/reference-host.md'):
            self.assertTrue((ROOT/path).is_file(),path)
    def test_workspace_release_versions_match(self):
        manifest = tomllib.loads((ROOT / "Cargo.toml").read_text())
        version = manifest["workspace"]["package"]["version"]
        lock = tomllib.loads((ROOT / "Cargo.lock").read_text())
        for member in manifest["workspace"]["members"]:
            crate = tomllib.loads((ROOT / member / "Cargo.toml").read_text())["package"]
            self.assertEqual(crate["version"], {"workspace": True})
            entries = [p for p in lock["package"] if p["name"] == crate["name"]]
            self.assertEqual([p["version"] for p in entries], [version])
        self.assertIn(f"`{version}`", (ROOT / "README.md").read_text())
    def test_gain_example_package_references_match_config(self):
        config = json.loads((ROOT / "examples/gain/plugin.config.json").read_text())
        package = re.sub(r"[^A-Za-z0-9]+", "-", config["name"]).strip("-") + ".wap"
        for path in (".github/workflows/ci.yml", "docker/README.md",
                     "docker/entrypoint.sh", "scripts/verify-public.sh",
                     "docs/reference-host.md", "README.md"):
            with self.subTest(path=path):
                source = (ROOT / path).read_text()
                names = re.findall(r"examples/gain/build/wyldtone/([A-Za-z0-9_-]+\.wap)", source)
                self.assertTrue(names, path)
                self.assertEqual(set(names), {package})
    def test_no_distributed_prebuilt_plugins(self):
        for suffix in ('*.wap','*.wasm'):
            self.assertEqual(list(ROOT.rglob(suffix)), [])

if __name__=='__main__':unittest.main()
