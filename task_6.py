import re


class User:
    """Простой пользователь с проверкой email"""

    def __init__(self, first_name, last_name, email):
        """Инициализация пользователя"""
        self.first_name = first_name
        self.last_name = last_name
        self.email = email

    @property
    def first_name(self):
        """Геттер для имени пользователя"""

        return self._first_name

    @first_name.setter
    def first_name(self, value):
        """Сеттер для имени пользователя"""
        self._first_name = value

    @property
    def last_name(self):
        """Геттер для фамилии пользователя"""
        return self._last_name

    @last_name.setter
    def last_name(self, value):
        """Сеттер для фамилии пользователя"""
        self._last_name = value

    @property
    def email(self):
        """Геттер для email пользователя"""
        return self._email

    @email.setter
    def email(self, value):
        """Сеттер для email пользователя с проверкой формата"""
        if not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", value):
            raise ValueError("Неверный email")
        self._email = value


u = User("Иван", "Иванов", "ivan@test.com")
print(u.first_name, u.last_name, u.email)

u.first_name = "Пётр"
u.email = "new@mail.com"
print(u.first_name, u.last_name, u.email)
