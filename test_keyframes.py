import unittest
from motion_math import sample_keyframes
class Tests(unittest.TestCase):
    def test_boundaries(self):
        p=[(0,10),(2,30),(4,0)]
        self.assertEqual([sample_keyframes(p,t) for t in (-1,0,1,2,3,4,5)],[10,10,20,30,15,0,0])
    def test_invalid(self):
        for p in ([],[(0,1),(0,2)],[(1,2),(0,1)],[(0,1),(1,float("nan"))]):
            with self.assertRaises(ValueError):sample_keyframes(p,0)
    def test_unknown_ease(self):
        with self.assertRaises(ValueError):sample_keyframes([(0,0),(1,1)],-1,"bad")
    def test_monotone(self):
        x=[sample_keyframes([(0,0),(1,100)],i/100) for i in range(101)]
        self.assertEqual(x,sorted(x))