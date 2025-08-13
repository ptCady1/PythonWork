import unittest
from FirstClass import FirstClass

class TestCase(unittest.TestCase):



    def test_initial_all_attributes(self):
        """Basic Test"""
        firstSeat = FirstClass("first","Bob","no")
        assert  firstSeat.seat_class == 'first'
        assert  firstSeat.name == 'Bob'
        assert  firstSeat.disabled_seat == 'no'


if __name__ == '__main__':
    unittest.main()