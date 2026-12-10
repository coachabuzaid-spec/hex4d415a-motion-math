import math
import unittest
from motion_math import clamp,ease,progress,project,bezier,caption_lines

class MotionTests(unittest.TestCase):
    def test_clamp(self): self.assertEqual([clamp(x) for x in (-1,.5,2)],[0,.5,1])
    def test_easing(self):
        for mode in ("smooth","cinematic","out","in"):
            self.assertEqual(ease(0,mode),0)
            self.assertEqual(ease(1,mode),1)
            values=[ease(i/100,mode) for i in range(101)]
            self.assertEqual(values,sorted(values))
    def test_unknown_mode(self):
        with self.assertRaises(ValueError): ease(.5,"unknown")
    def test_progress(self):
        self.assertEqual(progress(1,0,2),.5)
        self.assertEqual(progress(-10,0,2),0)
        self.assertEqual(progress(10,0,2),1)
        with self.assertRaises(ValueError): progress(0,2,1)
    def test_numeric_rejection(self):
        for x in (float("nan"),float("inf"),True,"1",10**1000):
            with self.subTest(x=type(x)),self.assertRaises(ValueError): clamp(x)
    def test_projection(self):
        self.assertEqual(project(540,960,0),(540,960,1))
        self.assertLess(project(800,960,500)[2],1)
        self.assertGreater(project(800,960,-200)[2],1)
    def test_bad_camera(self):
        for c in (None,(),(1,2,3),(0,float("nan"))):
            with self.assertRaises(ValueError): project(0,0,0,camera=c)
    def test_bad_depth(self):
        with self.assertRaises(ValueError): project(0,0,-800)
    def test_bezier(self):
        p=((0,0),(0,100),(100,100),(100,0))
        self.assertEqual(bezier(p,0),(0,0))
        self.assertEqual(bezier(p,1),(100,0))
        self.assertEqual(bezier(p,.5),(50,75))
    def test_bad_points(self):
        for p in (None,[(0,0)]*3,[(0,0)]*3+[None],[(0,0)]*3+[(0,float("inf"))]):
            with self.assertRaises(ValueError): bezier(p,.5)
    def test_caption(self): self.assertEqual(caption_lines("a short test of line wrapping",16),["a short test of","line wrapping"])
    def test_caption_rejection(self):
        for text,chars,lines in (("",10,2),("word",2,2),("one two",3,1),("x",0,2),("x",True,2),("x"*50001,26,2)):
            with self.assertRaises(ValueError): caption_lines(text,chars,lines)
if __name__=="__main__": unittest.main()