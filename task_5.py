class MyCollection:
    """Класс коллекции для примера работы функций"""

    def __init__(self, items):
        """Сохраняет список элементов"""
        self.items = items

    def __len__(self):
        """Возвращает количество элементов"""
        return len(self.items)

    def __iter__(self):
        """Позволяет перебирать элементы"""
        return iter(self.items)

    def __getitem__(self, index):
        """Возвращает элемент по индексу"""
        return self.items[index]


def my_len(obj):
    """Возвращает длину объекта"""
    return obj.__len__()


def my_sum(obj):
    """Возвращает сумму элементов"""
    total = 0
    for item in obj:
        total += item
    return total


def my_min(obj):
    """Возвращает минимальный элемент"""
    minimum = obj[0]
    for item in obj:
        if item < minimum:
            minimum = item
    return minimum


data = MyCollection([5, 3, 8, 1])

print(my_len(data))
print(my_sum(data))
print(my_min(data))
