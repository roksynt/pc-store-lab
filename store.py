"""Учебный каталог. Все цены заданы целым числом рублей."""
import csv
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Laptop:
    sku: str
    model: str
    ram_gb: int
    price: int
    stock: int


def load_catalog(path=Path(__file__).with_name("catalog.csv")):
    with open(path, encoding="utf-8", newline="") as stream:
        return {
            row["sku"]: Laptop(row["sku"], row["model"], int(row["ram_gb"]),
                               int(row["price"]), int(row["stock"]))
            for row in csv.DictReader(stream)
        }


def find_laptops(catalog, *, minimum=0, maximum=None, ram_gb=None, available=True):
    """Границы цены включаются в результат. Фильтры действуют одновременно."""
    return [
        item for item in catalog.values()
        if minimum <= item.price
        and (maximum is None or item.price <= maximum)
        and (ram_gb is None or item.ram_gb == ram_gb)
        and (not available or item.stock > 0)
    ]


def order_total(catalog, cart):
    """Проверить количества по текущему остатку перед расчётом заказа."""
    total = 0
    for sku, quantity in cart.items():
        item = catalog[sku]
        if type(quantity) is not int or quantity < 1:
            raise ValueError("Количество должно быть положительным целым числом")
        if quantity > item.stock:
            raise ValueError(f"{item.model}: доступно {item.stock} шт.")
        total += item.price * quantity
    return total


if __name__ == "__main__":
    products = load_catalog()
    for laptop in find_laptops(products, maximum=45000, ram_gb=16):
        print(f"{laptop.model} | {laptop.ram_gb} ГБ | {laptop.price} ₽")
    print("Итого за два ноутбука:", order_total(products, {"NB-01": 2}), "₽")
