class BinaryNumber:
    """Класс для работы с двоичными числами"""

    def __init__(self, value):
        """Инициализирует число"""
        self.value = value

    def __and__(self, other):
        """Выполняет побитовое AND"""
        return BinaryNumber(self.value & other.value)

    def __or__(self, other):
        """Выполняет побитовое OR"""
        return BinaryNumber(self.value | other.value)

    def __xor__(self, other):
        """Выполняет побитовое XOR"""
        return BinaryNumber(self.value ^ other.value)

    def __invert__(self):
        """Выполняет побитовое NOT"""
        return BinaryNumber(~self.value)

    def __repr__(self):
        return bin(self.value)


a = BinaryNumber(5)
b = BinaryNumber(3)

print(a & b)
print(a | b)
print(a ^ b)
print(~a)