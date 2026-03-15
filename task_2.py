import math


class Vector:
    """Класс для работы с векторами"""

    def __init__(self, x, y):
        """Создание вектора"""
        self.x = x
        self.y = y

    def __add__(self, other):
        """Складывание двух векторов"""
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        """Вычитание одного вектора из другого"""
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, number):
        """Умножает вектор на число"""
        return Vector(self.x * number, self.y * number)

    def __lt__(self, other):
        """Сравнивает длину векторов"""
        return self.length() < other.length()

    def __eq__(self, other):
        """Проверяет равенство векторов"""
        return self.x == other.x and self.y == other.y

    def length(self):
        """Возвращает длину вектора"""
        return math.sqrt(self.x ** 2 + self.y ** 2)

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"


v1 = Vector(3, 4)
v2 = Vector(1, 2)

print(v1 + v2)
print(v1 - v2)
print(v1 * 3)

print(v1.length())

print(v1 < v2)
print(v1 == v2)
