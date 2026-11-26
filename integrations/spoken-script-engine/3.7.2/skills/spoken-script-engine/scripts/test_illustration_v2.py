#!/usr/bin/env python3
import unittest
from pathlib import Path
from openpyxl import load_workbook
from validate_illustration_workbook import validate
from illustration_assets_v2 import load_manifest, build_lock_manifest
from asset_path_bootstrap import ensure_asset_aliases
ROOT=Path(__file__).resolve().parents[1]
class IllustrationV2Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        ensure_asset_aliases(ROOT, domain='illustration')
        ensure_asset_aliases(ROOT, domain='ai_video')
    def test_current_candidate_workbook_roundtrip(self):
        workbook=ROOT/'assets/illustration/插画赛道三平台口播稿_结构参考_V4.0.xlsx'
        baseline=ROOT/'assets/illustration/source/1118illustration_spoken_原表保留_补充18篇_V2.0.xlsx'
        result=validate(workbook,baseline)
        self.assertTrue(result['passed'], '\n'.join(result['errors']))
        self.assertEqual(result['checks']['script_count'],18)
    def test_lock_manifest_contains_72_immutable_cells(self):
        m=load_manifest(); lock=build_lock_manifest(m)
        self.assertEqual(len(lock['scripts']),18)
        self.assertEqual(len(lock['scripts'])*len(lock['fields']),72)
    def test_benchmark_is_not_scored_or_rewritten(self):
        m=load_manifest(); b=m['benchmark_governance']
        self.assertEqual(b['classification'],'BENCHMARK')
        self.assertIn('never_score',b['treatment'])
        self.assertIn('never_rewrite',b['treatment'])
    def test_ai_video_sample_is_structure_only(self):
        m=load_manifest()
        self.assertEqual(m['ai_video_sample_use']['allowed_scope'],'production_table_structure_and_execution_field_design_only')
        self.assertIn('8-segment-per-script',m['ai_video_sample_use']['forbidden_scope'])
    def test_title_v4_has_precedence(self):
        m=load_manifest()
        self.assertEqual(m['title_precedence']['primary'],'COVER-TITLE-GUIDE-V4')
        self.assertIn('V4 guide overrides',m['title_precedence']['conflict_rule'])
    def test_ai_video_user_sample_structure(self):
        p=ROOT/'assets/ai-video/current/AI视频_三平台口播稿_样例_20261123.xlsx'
        wb=load_workbook(p,data_only=True)
        self.assertEqual(wb.sheetnames,['00_使用总览','01_抖音','02_视频号','03_小红书','04_拍摄执行卡','05_AI数字人口播执行卡'])
        script_count=sum(sum(1 for r in range(2,wb[s].max_row+1) if wb[s].cell(r,1).value) for s in ['01_抖音','02_视频号','03_小红书'])
        self.assertEqual(script_count,9)
        self.assertEqual(wb['04_拍摄执行卡'].max_row-1,72)
        self.assertEqual(wb['05_AI数字人口播执行卡'].max_row-4,101)
        self.assertEqual(wb['05_AI数字人口播执行卡'].max_column,37)
        wb.close()
if __name__=='__main__': unittest.main(verbosity=2)
