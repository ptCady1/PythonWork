import unittest
from EconomyClass import EconomyClass

class TestCase(unittest.TestCase):



    def test_initial_all_attributes(self):
        """Basic Test"""
        economySeat = EconomyClass("first","Bob","no")
        assert  economySeat.seat_class == 'first'
        assert  economySeat.name == 'Bob'
        assert  economySeat.disabled_seat == 'no'


if __name__ == '__main__':
    unittest.main()