import unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from engine import run

class EngineTests(unittest.TestCase):

    def r(self,**kw): return dict(key='report.style',scope='global',value='Concise',source='P1',**kw)
    def test_unapproved(self): self.assertEqual(len(run({'candidates':[self.r()]})['pending']),1)
    def test_approved(self): self.assertEqual(len(run({'candidates':[self.r(approved=True)]})['active_rules']),1)
    def test_conflict(self): self.assertEqual(len(run({'profile':[self.r()],'candidates':[dict(self.r(approved=True),value='Detailed')]})['conflicts']),1)
    def test_replace(self): self.assertEqual(run({'profile':[self.r()],'candidates':[dict(self.r(approved=True,replace=True),value='Detailed')]})['active_rules'][0]['value'],'Detailed')
    def test_secret(self): self.assertEqual(len(run({'candidates':[dict(self.r(approved=True),value='password abc')]})['rejected']),1)
    def test_sensitive(self): self.assertEqual(len(run({'candidates':[self.r(approved=True,sensitive=True)]})['rejected']),1)
    def test_scope(self): self.assertEqual(run({'scope':'p','profile':[self.r(),dict(self.r(),scope='p',value='Detailed')]})['active_rules'][0]['value'],'Detailed')
    def test_duplicate(self): self.assertRaises(ValueError,run,{'profile':[self.r(),self.r()]})
    def test_invalid_approval(self): self.assertRaises(ValueError,run,{'candidates':[self.r(approved='yes')]})
    def test_no_persistence(self): self.assertFalse(run({})['persisted'])

if __name__=="__main__": unittest.main()
