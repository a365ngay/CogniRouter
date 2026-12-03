import unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from engine import run

class EngineTests(unittest.TestCase):

    def a(self,i='1',**kw): return dict({'id':i,'fingerprint':'x','strategy':'retry','outcome':'failed','evidence':'test fails'},**kw)
    def r(self,a,**kw): return run(dict({'fingerprint':'x','attempts':a},**kw))
    def test_repeat(self): self.assertEqual(self.r([self.a(),self.a('2')])['action'],'SWITCH_STRATEGY')
    def test_budget(self): self.assertEqual(self.r([self.a(),self.a('2')],retry_budget=2)['action'],'ESCALATE')
    def test_other(self): self.assertEqual(self.r([self.a(fingerprint='y')])['matching_attempts'],0)
    def test_pass(self): self.assertEqual(self.r([self.a(outcome='passed')])['action'],'VERIFY')
    def test_unproven(self): self.assertEqual(self.r([self.a(outcome='passed',evidence='')])['action'],'COLLECT_EVIDENCE')
    def test_unknown(self): self.assertEqual(self.r([self.a(outcome='unknown')])['action'],'COLLECT_EVIDENCE')
    def test_first(self): self.assertEqual(self.r([self.a()])['action'],'DIAGNOSE')
    def test_duplicate(self): self.assertRaises(ValueError,self.r,[self.a(),self.a()])
    def test_bad_status(self): self.assertRaises(ValueError,self.r,[self.a(outcome='fixed')])
    def test_no_claim(self): self.assertFalse(self.r([self.a(outcome='passed')])['verified_fixed'])

if __name__=="__main__": unittest.main()
