"""
test_cash_register.py

Unit tests for CashRegister using the Python standard library.
Run:  python -m unittest test_cash_register.py -v
"""

import io
import unittest
from contextlib import redirect_stdout

from lib.cash_register import CashRegister


class TestCashRegister(unittest.TestCase):

    def test_defaults(self):
        cr = CashRegister()
        self.assertEqual(cr.discount, 0)
        self.assertEqual(cr.total, 0)
        self.assertEqual(cr.items, [])
        self.assertEqual(cr.previous_transactions, [])

    def test_add_item(self):
        cr = CashRegister()
        cr.add_item("apple", 1.0, 3)
        self.assertAlmostEqual(cr.total, 3.0)
        self.assertEqual(cr.items, ["apple"])
        self.assertEqual(
            cr.previous_transactions,
            [{"item": "apple", "price": 1.0, "quantity": 3}],
        )

    def test_apply_discount(self):
        cr = CashRegister(discount=20)
        cr.add_item("shirt", 50.0, 1)
        cr.apply_discount()
        self.assertAlmostEqual(cr.total, 40.0)
        self.assertEqual(cr.previous_transactions, [])
        self.assertEqual(cr.items, [])

    def test_apply_discount_empty(self):
        cr = CashRegister(discount=10)
        buf = io.StringIO()
        with redirect_stdout(buf):
            cr.apply_discount()
        self.assertIn("There is no discount to apply.", buf.getvalue())
        self.assertEqual(cr.total, 0)

    def test_void_last_transaction(self):
        cr = CashRegister()
        cr.add_item("pen", 2.0, 5)    # total 10
        cr.add_item("book", 10.0, 1)  # total 20
        cr.void_last_transaction()    # total 10
        self.assertAlmostEqual(cr.total, 10.0)
        self.assertEqual(cr.items, ["pen"])
        self.assertEqual(len(cr.previous_transactions), 1)

    def test_void_empty(self):
        cr = CashRegister()
        buf = io.StringIO()
        with redirect_stdout(buf):
            cr.void_last_transaction()
        self.assertIn("There is no transaction to void.", buf.getvalue())

    def test_invalid_discounts(self):
        for bad in (-1, 101, "20", 20.5, True, False):
            buf = io.StringIO()
            with redirect_stdout(buf):
                cr = CashRegister(discount=bad)
            self.assertEqual(cr.discount, 0)
            self.assertIn("Not valid discount", buf.getvalue())


if __name__ == "__main__":
    unittest.main()