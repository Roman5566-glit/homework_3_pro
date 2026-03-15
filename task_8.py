class Price:
    """Цена с округлением до 2 знаков"""

    def __init__(self, value):
        """Создает цену"""
        self.value = round(value, 2)

    def __add__(self, other):
        """Сложение цен"""
        return Price(self.value + other.value)

    def __sub__(self, other):
        """Вычитание цен"""
        return Price(self.value - other.value)

    def __lt__(self, other):
        """Меньше ли цена"""
        return self.value < other.value

    def __eq__(self, other):
        """Равны ли цены"""
        return self.value == other.value

    def __repr__(self):
        return f"${self.value:.2f}"


total = Price(10.555) + Price(5.333)
print(total)