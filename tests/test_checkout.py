import unittest
from datetime import date

from shop.catalog import get_page, search_products, total_pages
from shop.db import connect, seed
from shop.inventory import Inventory, OutOfStock
from shop.invoices import read_invoice
from shop.models import Account, CartItem, Coupon, Order
from shop.pricing import checkout_total
from shop.refunds import refund

TODAY = date(2027, 1, 10)


class PricingTest(unittest.TestCase):
    def test_free_shipping_over_threshold(self):
        cart = [CartItem(1, "모니터", 320000, 1)]
        coupon = Coupon("NEWYEAR", 0.1, date(2027, 1, 31))
        result = checkout_total(cart, coupon, TODAY)
        self.assertEqual(result["discount"], 32000)
        self.assertEqual(result["shipping"], 0)

    def test_shipping_fee_for_cheap_items(self):
        cart = [CartItem(2, "마우스패드", 12000, 1)]
        coupon = Coupon("NEWYEAR", 0.1, date(2027, 1, 31))
        self.assertEqual(checkout_total(cart, coupon, TODAY)["shipping"], 3000)


class CatalogTest(unittest.TestCase):
    def test_search(self):
        conn = connect()
        seed(conn, [(1, "기계식 키보드", 89000, 5), (2, "무선 마우스", 39000, 3)])
        self.assertEqual([p["id"] for p in search_products(conn, "키보드")], [1])

    def test_paging(self):
        items = list(range(40))
        self.assertEqual(total_pages(len(items)), 2)
        self.assertEqual(get_page(items, 2), list(range(20, 40)))


class InventoryTest(unittest.TestCase):
    def test_reserve_and_release(self):
        inv = Inventory({1: 3})
        inv.reserve(1, 2)
        inv.release(1, 1)
        self.assertEqual(inv.available(1), 2)

    def test_out_of_stock(self):
        with self.assertRaises(OutOfStock):
            Inventory({1: 1}).reserve(1, 2)


class InvoiceRefundTest(unittest.TestCase):
    def test_read_invoice(self):
        self.assertIn(b"INV-0001", read_invoice("INV-0001.txt"))

    def test_refund_marks_order(self):
        order = Order(1, 99000, 990)
        refund(order, Account(1, 990))
        self.assertEqual(order.status, "refunded")


if __name__ == "__main__":
    unittest.main()
