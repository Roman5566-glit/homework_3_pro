class Fraction:
    """Класс для работы с дробями"""

    def __init__(self, numerator, denominator):
        """Создаёт дробь numerator/denominator"""
        self.numerator = numerator
        self.denominator = denominator

    def __add__(self, other):
        """Складывает две дроби"""
        num = self.numerator * other.denominator + other.numerator * self.denominator
        den = self.denominator * other.denominator
        return Fraction(num, den)

    def __sub__(self, other):
        """Вычитает одну дробь из другой"""
        num = self.numerator * other.denominator - other.numerator * self.denominator
        den = self.denominator * other.denominator
        return Fraction(num, den)

    def __mul__(self, other):
        """Умножает дроби"""
        num = self.numerator * other.numerator
        den = self.denominator * other.denominator
        return Fraction(num, den)

    def __truediv__(self, other):
        """Делит дроби"""
        num = self.numerator * other.denominator
        den = self.denominator * other.numerator
        return Fraction(num, den)

    def __repr__(self):
        """Возвращает строку вида numerator/denominator"""
        return f"{self.numerator}/{self.denominator}"


a = Fraction(1, 2)
b = Fraction(3, 5)

print(a + b)
print(a - b)
print(a * b)
print(a / b)
