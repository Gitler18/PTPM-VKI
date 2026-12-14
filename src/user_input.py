from abc import ABC, abstractmethod


class UserInputInterface(ABC):
    """Абстрактный базовый класс (интерфейс) для ввода данных."""
    @abstractmethod
    def get_input(self) -> str:
        pass


class ConsoleUserInput(UserInputInterface):
    """Реализация ввода через консоль."""
    def get_input(self) -> str:
        return input("Введите три стороны треугольника через пробел (например, 3 4 5): ")