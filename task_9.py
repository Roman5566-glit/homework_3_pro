class ProductWithGetSet:
    """Товар с get/set"""

    def __init__(self, name, price):
        self.name = name
        self._price = 0
        self.set_price(price)

    def get_price(self):
        """Вернуть цену"""
        return self._price

    def set_price(self, value):
        """Задать цену"""
        if value < 0:
            raise ValueError("Цена < 0")
        self._price = value


class ProductWithProperty:
    """Товар с property."""

    def __init__(self, name, price):
        self.name = name
        self.price = price

    @property
    def price(self):
        """Цена"""
        return self._price

    @price.setter
    def price(self, value):
        """Задать цену"""
        if value < 0:
            raise ValueError("Цена < 0")
        self._price = value


class PriceDescriptor:
    """Дескриптор цены"""

    def __get__(self, obj, owner):
        return obj._price

    def __set__(self, obj, value):
        if value < 0:
            raise ValueError("Цена < 0")
        obj._price = value


class ProductWithDescriptor:
    """Товар с дескриптором"""

    price = PriceDescriptor()

    def __init__(self, name, price):
        self.name = name
        self.price = price


p1 = ProductWithGetSet("Phone", 500)
print(p1.get_price())
p1.set_price(600)
print(p1.get_price())

p2 = ProductWithProperty("Laptop", 1000)
print(p2.price)
p2.price = 1100
print(p2.price)

p3 = ProductWithDescriptor("Tablet", 300)
print(p3.price)
p3.price = 350
print(p3.price)

try:
    p3.price = -10
except ValueError as e:
    print(e)
