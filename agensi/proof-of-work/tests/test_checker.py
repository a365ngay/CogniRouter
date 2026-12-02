import copy
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('checker', BASE/'scripts/check_audit.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

class CheckerTests(unittest.TestCase):
    def setUp(self):
        self.a = json.loads((BASE/'examples/demo-audit.json').read_text())
        self.root = BASE/'examples'
    def check(self): return m.validate(self.a, self.root)
    def test_demo(self):
        r,c=self.check(); self.assertEqual(c,0); self.assertEqual(r['verified_fraction'],'1/3'); self.assertEqual(r['computed_decision'],'NOT_READY')
    def test_claim_only(self):
        self.a['evidence'][0]['kind']='claim'
        for k in ('path','sha256','excerpt'): self.a['evidence'][0].pop(k)
        with self.assertRaises(m.Invalid): self.check()
    def test_no_evidence(self):
        self.a['criteria'][0]['evidence_ids']=[]
        with self.assertRaises(m.Invalid): self.check()
    def test_wrong_decision(self):
        self.a['decision']='READY'
        with self.assertRaises(m.Invalid): self.check()
    def test_hash_mismatch(self):
        self.a['evidence'][0]['sha256']='0'*64
        r,c=self.check(); self.assertEqual(c,1); self.assertEqual(r['verified_fraction'],'0/3'); self.assertEqual(r['downgraded_to_unknown'],['R1','R2'])
    def test_excerpt_mismatch(self):
        self.a['evidence'][0]['excerpt']['text']='forged'
        self.assertEqual(self.check()[1],1)
    def test_path_traversal(self):
        for path in ('../secret','/etc/passwd','C:/secret','a\\b','x/../y','./x'):
            with self.subTest(path=path):
                self.a['evidence'][0]['path']=path; self.assertEqual(self.check()[1],1)
    def test_missing_file(self):
        self.a['evidence'][0]['path']='missing.txt'; self.assertEqual(self.check()[1],1)
    def test_symlink(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); (root/'link').symlink_to(self.root/'delivered-report.txt')
            self.a['evidence'][0]['path']='link'; self.assertEqual(m.validate(self.a,root)[1],1)
    def test_unknown_reference(self):
        self.a['criteria'][0]['evidence_ids']=['missing']
        with self.assertRaises(m.Invalid): self.check()
    def test_duplicate_ids(self):
        self.a['criteria'].append(copy.deepcopy(self.a['criteria'][0]))
        with self.assertRaises(m.Invalid): self.check()
    def test_no_root(self):
        r,c=m.validate(self.a); self.assertEqual(c,1); self.assertEqual(r['verified_fraction'],'0/3')
    def test_optional_does_not_gate(self):
        self.a['criteria'][1].update(required=False,critical=False,critical_reason=''); self.a['criteria'][2]['required']=False; self.a['decision']='READY'
        r,c=self.check(); self.assertEqual(c,0); self.assertEqual(r['computed_decision'],'READY'); self.assertEqual(r['verified_fraction'],'1/1')
    def test_zero_denominator(self):
        self.a['criteria']=[]; r,c=self.check(); self.assertIsNone(r['verified_fraction']); self.assertEqual(r['computed_decision'],'NOT_READY')
    def test_critical_optional_invalid(self):
        self.a['criteria'][1]['required']=False
        with self.assertRaises(m.Invalid): self.check()
    def test_duplicate_json_key(self):
        with self.assertRaises(m.Invalid): json.loads('{"a":1,"a":2}',object_pairs_hook=m.no_duplicates)
    def test_nonlocal_unverified(self):
        e=self.a['evidence'][0]; e['kind']='observed-tool'
        for k in ('path','sha256','excerpt'): e.pop(k)
        r,c=self.check(); self.assertEqual(c,0); self.assertEqual(r['evidence_checks'][0]['state'],'NOT_CHECKED')
    def test_boolean_not_line_number(self):
        self.a['evidence'][0]['excerpt']['start_line']=True
        with self.assertRaises(m.Invalid): self.check()
    def test_partial_blocks(self):
        self.a['criteria'][0]['status']='PARTIAL'; r,c=self.check(); self.assertIn('R1',r['required_blockers']); self.assertEqual(r['verified_fraction'],'0/3')
    def test_na_not_denominator(self):
        self.a['criteria'][2].update(status='N/A',rationale='Explicitly not applicable in revised demo scope'); r,c=self.check(); self.assertEqual(r['verified_fraction'],'1/2')

if __name__=='__main__': unittest.main()
