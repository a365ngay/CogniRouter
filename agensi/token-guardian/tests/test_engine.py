import unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from engine import run

class EngineTests(unittest.TestCase):

    def r(self,items,budget=10): return run({'unit':'tokens','budget':budget,'items':items})
    def test_priority(self): self.assertEqual(self.r([{'id':'a','cost':7},{'id':'b','cost':6,'priority':3}])['selected'],['b'])
    def test_required(self): self.assertEqual(self.r([{'id':'a','cost':11,'required':True}])['required_overflow'],1)
    def test_defer(self): self.assertEqual(self.r([{'id':'a','cost':11}])['deferred'],['a'])
    def test_dedup(self): self.assertEqual(len(self.r([{'id':i,'cost':3,'sha256':'a'*64,'dedup_safe':True} for i in 'ab'])['aliases']),1)
    def test_no_dedup(self): self.assertEqual(len(self.r([{'id':i,'cost':3,'sha256':'a'*64} for i in 'ab'])['selected']),2)
    def test_invalid_cost(self): self.assertRaises(ValueError,self.r,[{'id':'a','cost':-1}])
    def test_duplicate_id(self): self.assertRaises(ValueError,self.r,[{'id':'a','cost':1}]*2)
    def test_bad_hash(self): self.assertRaises(ValueError,self.r,[{'id':'a','cost':1,'sha256':'x'}])
    def test_no_claim(self): self.assertIsNone(self.r([])['actual_savings'])
    def test_boundary(self): self.assertEqual(self.r([{'id':'a','cost':10}])['planned_cost'],10)

if __name__=="__main__": unittest.main()
