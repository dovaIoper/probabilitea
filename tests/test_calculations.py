import unittest
from original_solutions import MATH14_Act1_Cordova as a1,MATH14_Act2_Cordova as a2,MATH14_Act3_Cordova as a3,MATH14_Act4_Cordova as a4,MATH14_Act5_Cordova as a5,MATH14_Act6_Cordova as a6
class TestMath(unittest.TestCase):
 def test_1(self):
  r,c,n,j=a1.calculate({'Laptop':{'CpE':54,'IT':66},'Desktop':{'CpE':30,'IT':22},'Tablet':{'CpE':10,'IT':18}}); self.assertEqual(n,200); self.assertAlmostEqual(j['Laptop']['CpE'],.27)
 def test_2(self):
  x,y=a2.marginals({(0,0):.2,(0,1):.3,(1,0):.5}); self.assertAlmostEqual(x[0],.5); self.assertAlmostEqual(y[0],.7)
 def test_3(self):
  _,m,d=a3.sampling([2,4,6,8,10],3); self.assertAlmostEqual(a3.moments(a3.distribution(m))[1],4/3); self.assertAlmostEqual(a3.moments(a3.distribution(d))[1],2.4)
 def test_4(self): self.assertAlmostEqual(a4.probability(48,9,36,upper=45),.02275013); self.assertAlmostEqual(a4.cutoff(35,8,64,.95),36.6448536)
 def test_5(self): self.assertEqual(a5.minimum_size(1.6,.2),(246,246)); self.assertAlmostEqual(a5.se_mean(2,100),.2)
 def test_6(self): self.assertAlmostEqual(a6.ci_prop(148,400,1.96)[0],.3226852,places=6)
