"""Проверки каталога и корзины. Запуск: python -m unittest -v"""
import unittest

from store import find_laptops, load_catalog, order_total


class StoreTests(unittest.TestCase):
    def setUp(self):
        self.items = load_catalog()

    def test_exact_price_and_memory(self):
        result = find_laptops(self.items, minimum=45000, maximum=45000, ram_gb=16)
        self.assertEqual([x.sku for x in result], ["NB-01"])

    def test_combined_filters(self):
        result = find_laptops(self.items, maximum=45000, ram_gb=16)
        self.assertEqual([x.sku for x in result], ["NB-01"])

    def test_no_matches(self):
        self.assertEqual(find_laptops(self.items, maximum=40000, ram_gb=32), [])

    def test_last_two_units(self):
        self.assertEqual(order_total(self.items, {"NB-01": 2}), 90000)

    def test_excess_quantity(self):
        with self.assertRaisesRegex(ValueError, "доступно 2"):
            order_total(self.items, {"NB-01": 3})

    def test_unavailable_item(self):
        with self.assertRaisesRegex(ValueError, "доступно 0"):
            order_total(self.items, {"NB-04": 1})

    def test_invalid_quantity(self):
        for qty in [0, -1, 1.5, True]:
            with self.subTest(qty=qty), self.assertRaises(ValueError):
                order_total(self.items, {"NB-01": qty})

    def test_mixed_cart_and_removal(self):
        cart = {"NB-01": 2, "NB-02": 1}
        self.assertEqual(order_total(self.items, cart), 127900)
        del cart["NB-01"]
        self.assertEqual(order_total(self.items, cart), 37900)


if __name__ == "__main__":
    unittest.main()
