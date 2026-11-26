import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class ReleaseAlignmentV363Tests(unittest.TestCase):
    def test_package_and_core_versions_are_distinct_and_aligned(self):
        meta = json.loads((ROOT / "PACKAGE-METADATA.json").read_text(encoding="utf-8"))
        config = json.loads((ROOT / "assets/connection-config.json").read_text(encoding="utf-8"))
        self.assertEqual(meta["skill_package_version"], meta["plugin_release_target"])
        self.assertEqual(meta["skill_core_version"], "3.6.1")
        self.assertEqual(meta["skill_runtime_overlay_version"], "3.6.1")
        self.assertEqual(config["version"], meta["skill_package_version"])
        self.assertEqual(config["spoken"]["workflow_release"]["version"], "3.7.0")
        binding = config["private_knowledge"]
        self.assertEqual(binding["visibility_required"], "private")
        self.assertEqual(binding["registry_path"], "KNOWLEDGE-REGISTRY.json")
        self.assertNotEqual(binding["repository"], config["spoken"]["repository"])
        self.assertEqual(config["release"]["skill_package_version"], config["version"])
        plugin = ROOT.parents[1]
        for name in ("plugin.json", ".codex-plugin/plugin.json"):
            manifest = plugin / name
            if manifest.is_file():
                self.assertEqual(json.loads(manifest.read_text())["version"], meta["plugin_release_target"])
        self.assertEqual(config["spoken"]["version"], "3.6.1")
        self.assertEqual(config["spoken"]["active_overlay_path"], "releases/3.6.1/")

    def test_legacy_alignment_test_is_not_in_current_regression_runner(self):
        runner = (ROOT / "scripts/run_pipeline_v3_6.py").read_text(encoding="utf-8")
        self.assertNotIn("test_release_alignment_v360.py", runner)
        entry = (ROOT / "scripts/run_pipeline_v3_6_1.py").read_text(encoding="utf-8")
        self.assertIn("test_acceptance_contract_v361.py", entry)
        self.assertIn("test_release_manifest_v361.py", entry)

if __name__ == "__main__":
    unittest.main(verbosity=2)
