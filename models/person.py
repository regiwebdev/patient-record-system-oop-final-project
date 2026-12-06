import re
from abc import ABC, abstractmethod
from datetime import date, datetime


class Person(ABC):
    """Abstract base class for everyone in the system."""

    PHONE_PATTERN = re.compile(r"^\+?[0-9 ()-]{7,20}$")

    def __init__(self, name, phone, date_of_birth):
        self.name = name                    # every value goes through a validating setter
        self.phone = phone
        self.date_of_birth = date_of_birth

    @staticmethod
    def is_valid_phone(phone):
        """Static method: needs no object. Empty is allowed (phone is optional)."""
        return phone == "" or bool(Person.PHONE_PATTERN.match(phone))

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not value or not value.strip():
            raise ValueError("Name cannot be empty")
        self.__name = value.strip()

    @property
    def phone(self):
        return self.__phone

    @phone.setter
    def phone(self, value):
        value = (value or "").strip()
        if not Person.is_valid_phone(value):
            raise ValueError("Phone must contain 7 to 20 digits (it may start with +)")
        self.__phone = value

    @property
    def date_of_birth(self):
        return self.__date_of_birth

    @date_of_birth.setter
    def date_of_birth(self, value):
        try:
            born = datetime.strptime(str(value), "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("Date of birth must be in YYYY-MM-DD format")
        if born > date.today():
            raise ValueError("Date of birth cannot be in the future")
        self.__date_of_birth = str(value)

    @abstractmethod
    def get_summary(self):
        """Every subclass must describe itself in its own way (polymorphism)."""

    def __str__(self):
        return self.get_summary()
