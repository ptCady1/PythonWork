import unittest
from BusinessClass import BusinessClass

class TestCase(unittest.TestCase):



    def test_initial_all_attributes(self):
        """Basic Test"""
        businessSeat = BusinessClass("first","Bob","no")
        assert  businessSeat.seat_class == 'first'
        assert  businessSeat.name == 'Bob'
        assert  businessSeat.disabled_seat == 'no'


if __name__ == '__main__':
    unittest.main()