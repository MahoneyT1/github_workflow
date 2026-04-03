import unittest
from app.utils.add import add
from app.utils.sub import sub


class TestMathUtils(unittest.TestCase):
    """Testing edge cases
    """

    def test_add(self):
        self.assertEqual(add(2, 2), 4)

    def test_add_negetive(self):
        self.assertEqual(add(-3, 2), -1)

    def test_sub(self):
        self.assertEqual(sub(2, 1), 1)

    def test_sub_negetive(self):
        self.assertEqual(sub(-3, 1), -4)


if __name__ == 'Main':
    unittest.main()