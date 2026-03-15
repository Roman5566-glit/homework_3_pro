import math


class Vector:
    """Класс для работы с n-мерными векторами"""

    def __init__(self, *coords):
        """Создает вектор из координат"""
        self.coords = coords

    def __add__(self, other):
        """Сложение двух векторов"""
        return Vector(*[a + b for a, b in zip(self.coords, other.coords)])

    def __sub__(self, other):
        """Вычитание векторов"""
        return Vector(*[a - b for a, b in zip(self.coords, other.coords)])

    def __mul__(self, other):
        """Скалярное произведение"""
        return sum(a * b for a, b in zip(self.coords, other.coords))

    def length(self):
        """Длина вектора"""
        return math.sqrt(sum(x ** 2 for x in self.coords))

    def __gt__(self, other):
        """Сравнение векторов по длине (больше)"""
        return self.length() > other.length()

    def __lt__(self, other):
        """Сравнение векторов по длине (меньше)"""
        return self.length() < other.length()

    def __repr__(self):
        return f"Vector{self.coords}"


v1 = Vector(1, 2, 3)
v2 = Vector(4, 5, 6)

print(v1 + v2)
print(v1 - v2)
print(v1 * v2)
print(v1 > v2)
