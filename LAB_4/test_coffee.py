import unittest
from unittest.mock import Mock

from main import EspressoBar, LatteBar, Milk, Syrup, regular, student


class TestCoffee(unittest.TestCase):
    def test_espresso(self):
        coffee = EspressoBar().create_drink()
        self.assertEqual((coffee.name, coffee.price), ("Эспрессо", 120))

    def test_latte(self):
        coffee = LatteBar().create_drink()
        self.assertEqual((coffee.name, coffee.price), ("Латте", 180))

    def test_decorators(self):
        base = EspressoBar().create_drink()
        drink = Syrup(Milk(base))
        self.assertEqual(drink.name, "Эспрессо + молоко + сироп")
        self.assertEqual(drink.price, 170)
        self.assertEqual(base.price, 120)

    def test_strategies(self):
        self.assertEqual(regular(170), 170)
        self.assertEqual(student(170), 153)

    def test_receipt(self):
        printer = Mock()
        total = EspressoBar().order([Milk, Syrup], student, printer)
        self.assertEqual(total, 153)
        printer.assert_called_once_with("Эспрессо + молоко + сироп", 153)

    def test_custom_strategy(self):
        discount = Mock(return_value=100)
        total = LatteBar().order([Syrup], discount, Mock())
        discount.assert_called_once_with(200)
        self.assertEqual(total, 100)


if __name__ == "__main__":
    unittest.main()
