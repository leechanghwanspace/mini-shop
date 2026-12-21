import unittest
from datetime import date

from shop.db import connect, seed
from shop.models import Account, CartItem, Coupon


class ModelTest(unittest.TestCase):
    def test_cart_item(self):
        item = CartItem(1, "키보드", 89000, 2)
        self.assertEqual(item.price * item.qty, 178000)

    def test_coupon(self):
        self.assertEqual(Coupon("WELCOME", 0.1, date(2027, 1, 31)).rate, 0.1)

    def test_account_default_points(self):
        self.assertEqual(Account(1).points, 0)

    def test_seed(self):
        conn = connect()
        seed(conn, [(1, "키보드", 89000, 5)])
        self.assertEqual(conn.execute("SELECT COUNT(*) FROM products").fetchone()[0], 1)


if __name__ == "__main__":
    unittest.main()
