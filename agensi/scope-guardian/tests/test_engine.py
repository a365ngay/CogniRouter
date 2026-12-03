import unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from engine import run

class EngineTests(unittest.TestCase):

    def test_allow(self): self.assertEqual(run({'allow':['src/*'],'changes':['src/a']})['status'],'PATH_CHECK_CLEAR')
    def test_protected(self): self.assertEqual(run({'allow':['src/*'],'protect':['src/a'],'changes':['src/a']})['flagged'][0]['status'],'PROTECTED')
    def test_default_deny(self): self.assertEqual(run({'changes':['a']})['flagged'][0]['status'],'OUT_OF_SCOPE')
    def test_traversal(self): self.assertRaises(ValueError,run,{'changes':['../a']})
    def test_absolute(self): self.assertRaises(ValueError,run,{'changes':['/a']})
    def test_windows(self): self.assertRaises(ValueError,run,{'changes':['C:/a']})
    def test_snapshot(self): self.assertEqual(len(run({'before':{'files':{'a':'a'*64}},'after':{'files':{'a':'b'*64,'b':'c'*64}}})['changes']),2)
    def test_delete(self): self.assertEqual(run({'before':{'files':{'a':'a'*64}},'after':{'files':{}}})['changes'][0]['path'],'a')
    def test_warning(self): self.assertEqual(run({'before':{'files':{},'warnings':['skipped']},'after':{'files':{}}})['status'],'REVIEW_REQUIRED')
    def test_no_claim(self): self.assertTrue(run({'changes':[]})['semantic_review_required'])

if __name__=="__main__": unittest.main()
