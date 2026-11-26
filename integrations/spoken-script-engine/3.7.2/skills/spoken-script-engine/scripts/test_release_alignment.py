#!/usr/bin/env python3
import json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PACKAGE_VERSION = json.loads((ROOT / 'PACKAGE-METADATA.json').read_text(encoding='utf-8'))['skill_package_version']

@unittest.skipUnless(PACKAGE_VERSION == '3.2.1', 'Historical v3.2.1 release fixture')
class ReleaseAlignmentTests(unittest.TestCase):
    def test_all_release_versions_are_321(self):
        meta=json.loads((ROOT/'PACKAGE-METADATA.json').read_text(encoding='utf-8'))
        root_plugin=json.loads((ROOT/'plugin.json').read_text(encoding='utf-8'))
        codex_plugin=json.loads((ROOT/'.codex-plugin/plugin.json').read_text(encoding='utf-8'))
        config=json.loads((ROOT/'assets/connection-config.json').read_text(encoding='utf-8'))
        self.assertEqual(meta['skill_package_version'],'3.2.1')
        self.assertEqual(root_plugin['version'],'3.2.1')
        self.assertEqual(codex_plugin['version'],'3.2.1')
        self.assertEqual(config['version'],'3.2.1')
        self.assertEqual(config['spoken']['version'],'3.2.1')
        self.assertEqual(config['spoken']['active_overlay_path'],'releases/3.2.1/')
        self.assertEqual(config['spoken']['source_release'],'20261122-ai-video-v5.0-samples-v1.0')
        self.assertEqual(root_plugin['name'],'spoken-script-engine')
        self.assertEqual(codex_plugin['name'],'spoken-script-engine')
    def test_engine_and_snapshot_contracts_are_not_mislabelled(self):
        meta=json.loads((ROOT/'PACKAGE-METADATA.json').read_text(encoding='utf-8'))
        config=json.loads((ROOT/'assets/connection-config.json').read_text(encoding='utf-8'))
        manifest=json.loads((ROOT/'assets/kb-snapshot/KB-MANIFEST.json').read_text(encoding='utf-8'))
        self.assertEqual(meta['spoken_batch_contract_version'],'3.0.0')
        self.assertEqual(config['release']['engine_contract_version'],'3.0.0')
        self.assertEqual(manifest['version'],'3.0.0')
        self.assertEqual(config['spoken']['base_path'],'releases/3.1.1/')
        self.assertEqual(config['spoken']['active_overlay_path'],'releases/3.2.1/')
    def test_corrected_v41_word_path_exists(self):
        self.assertTrue((ROOT/'assets/ai-video/AI视频赛道商业化与内容营销指导书_V4.1.docx').is_file())
    def test_connection_paths_exist(self):
        config=json.loads((ROOT/'assets/connection-config.json').read_text(encoding='utf-8'))
        self.assertTrue((ROOT/config['spoken']['sample_index_path'].replace('releases/3.2.1/','')).is_file())
        self.assertTrue((ROOT/config['spoken']['sample_governance_path'].replace('releases/3.2.1/','')).is_file())
        self.assertTrue((ROOT/config['spoken']['sample_runtime_contract_path']).is_file())
        self.assertTrue((ROOT/config['spoken']['sample_source_manifest_path']).is_file())
if __name__=='__main__': unittest.main(verbosity=2)
