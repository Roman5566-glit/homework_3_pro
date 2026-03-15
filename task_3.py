class Person:
    """Класс для представления человека"""

    def __init__(self, name, age):
        """Инициализирует имя и возраст"""
        self.name = name
        self.age = age

    def __lt__(self, other):
        """Сравнивает людей по возрасту"""
        return self.age < other.age

    def __eq__(self, other):
        """Проверяет равенство возраста"""
        return self.age == other.age

    def __gt__(self, other):
        """Проверяет, старше ли текущий объект"""
        return self.age > other.age

    def __repr__(self):
        return f"{self.name} ({self.age})"


people = [
    Person("Ivan", 30),
    Person("Anna", 20),
    Person("Oleg", 40)
]

people.sort()

print(people)
