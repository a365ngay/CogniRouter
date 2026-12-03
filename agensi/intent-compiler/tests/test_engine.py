import unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from engine import run

class EngineTests(unittest.TestCase):

    def r(self,**kw): return dict({'id':'R1','text':'Add login','priority':'must','source':'explicit','acceptance':['Valid user signs in']},**kw)
    def c(self,rows,**kw): return run(dict({'objective':'Login','requirements':rows},**kw))
    def test_ready(self): self.assertEqual(self.c([self.r()])['status'],'READY_FOR_REVIEW')
    def test_missing(self): self.assertEqual(self.c([self.r(acceptance=[])])['status'],'NEEDS_RESOLUTION')
    def test_inferred(self): self.assertEqual(self.c([self.r(source='inferred')])['status'],'NEEDS_RESOLUTION')
    def test_confirmed(self): self.assertEqual(self.c([self.r(source='inferred',confirmed=True)])['status'],'READY_FOR_REVIEW')
    def test_dependency(self): self.assertEqual(self.c([self.r(depends_on=['R2'])])['status'],'NEEDS_RESOLUTION')
    def test_cycle(self): self.assertEqual(self.c([self.r(depends_on=['R1'])])['status'],'NEEDS_RESOLUTION')
    def test_question(self): self.assertEqual(self.c([self.r()],questions=[{'id':'Q1','text':'Which DB?','blocking':True}])['status'],'NEEDS_RESOLUTION')
    def test_assumption(self): self.assertEqual(self.c([self.r()],assumptions=[{'id':'A1','text':'Has DB','critical':True}])['status'],'NEEDS_RESOLUTION')
    def test_duplicate(self): self.assertRaises(ValueError,self.c,[self.r(),self.r()])
    def test_no_authority(self): self.assertFalse(self.c([self.r()])['authorized_to_execute'])

if __name__=="__main__": unittest.main()
