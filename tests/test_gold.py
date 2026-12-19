import unittest
from pathlib import Path
import sys
import json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from validate_gold import audit,SCHEMA,skeleton,SECOND,CHECK,supported,interval
from jsonschema import Draft202012Validator

class Gold(unittest.TestCase):
    def setUp(self):
        self.raw=dict.fromkeys(SCHEMA['properties'],'')
        self.raw.update(doc_id='X',document_type='MR',template_version='v4.3',status='found',field='er_expost_net',scope='project',period='2022-01-01/2023-12-31',page='1',quote='Test total 1,230',unit='tCO2e',value_norm='1230',value_raw='1,230',section_title='Test',annotator='XX',granularity='core',evidence_type='table',annotated_at='2026-12-21T09:00:00+07:00')
    def run_check(self,**changes):
        r=dict(self.raw,**changes)
        return audit([r],{'X':dict(r,pdf_pages='2',monitoring_start='2022-01-01',monitoring_end='2023-12-31')},{('X',r['field'])},lambda d,p:'Test  total 1,230' if p==1 else 'Other text')
    def test_ok(self):
        self.assertEqual(self.run_check(),[])
    def test_wrong_page(self):
        self.assertIn('quote not on page',str(self.run_check(page='2')))
    def test_large_page(self):
        self.assertIn('out of range',str(self.run_check(page='3')))
    def test_number(self):
        self.assertTrue(self.run_check(value_norm='123'))
    def test_date(self):
        self.assertTrue(self.run_check(period='2022-02-30/2023-12-31'))
        self.assertTrue(self.run_check(annotated_at='2026-02-30T10:20:00Z'))
        with self.assertRaises(ValueError):
            interval('2023-01-01/2022-01-01')
    def test_meta(self):
        for change in [dict(scope='PA 1'),dict(annotator='AI_DRAFT'),dict(evidence_type=''),dict(granularity='detail')]:
            self.assertTrue(self.run_check(**change))
    def test_matrix(self):
        Draft202012Validator.check_schema(SCHEMA)
        self.assertEqual(len(skeleton()),215)
        self.assertEqual(sum(r['doc_id'] in SECOND for r in skeleton()),67)
    def test_missing(self):
        self.assertTrue(audit([],{}, {('X','location')},None))
    def test_vintage(self):
        rows=[self.raw]+[dict(self.raw,granularity='detail',period=f'{y}-01-01/{y}-12-31',vintage=str(y),quote='Year 600',value_norm='600',value_raw='600') for y in [2022,2023]]
        docs={'X':dict(self.raw,pdf_pages='2',monitoring_start='2022-01-01',monitoring_end='2023-12-31')}
        errors=audit(rows,docs,{('X','er_expost_net')},lambda d,p:'Test total 1,230 Year 600')
        self.assertIn('vintage sum',str(errors))
    def test_credit(self):
        rows=[dict(self.raw,field=f,period='',unit='',value_norm=json.dumps({'start':s,'end':'2023-12-31'})) for f,s in [('crediting_period','2022-02-01'),('monitoring_period','2022-01-01')]]
        docs={'X':dict(self.raw,pdf_pages='2',monitoring_start='2022-01-01',monitoring_end='2023-12-31')}
        errors=audit(rows,docs,{('X',r['field']) for r in rows},lambda d,p:'Test total 1,230')
        self.assertIn('monitoring outside crediting',str(errors))
