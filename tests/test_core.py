import unittest, core
class T(unittest.TestCase):
    def test_ok(self):
        self.assertEqual(core.merge_lww({'x': (1, 'a')}, {'x': (2, 'b')})['x'][1], 'b')
if __name__=='__main__': unittest.main()
