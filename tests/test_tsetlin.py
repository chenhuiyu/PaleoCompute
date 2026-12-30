import unittest
from paleocompute.tsetlin import Tsetlin
class TestTsetlin(unittest.TestCase):
    def test_switch(self):
        m=Tsetlin(3)
        self.assertEqual(m.action(),0)
        m.update(False)
        self.assertEqual(m.action(),1)
        for _ in range(10): m.update(True)
        self.assertEqual(m.state,6)
        for _ in range(3): m.update(False)
        self.assertEqual(m.action(),0)
