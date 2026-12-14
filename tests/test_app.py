import sys
import os

# Добавляем папку src в sys.path
sys.path.insert(0, os.path.abspath(
    os.path.join(os.path.dirname(__file__), '..', 'src')
))

import unittest
from unittest.mock import MagicMock, patch
from calculator import TriangleCalculator
from database import TriangleDatabase
from user_input import ConsoleUserInput
from external import EmailNotificationService
from controller import TriangleController


class TestTriangleProject(unittest.TestCase):

    def setUp(self):
        """Подготовка окружения перед каждым тестом."""
        self.calc = TriangleCalculator()
        self.db = TriangleDatabase(":memory:")
        self.ext_service = MagicMock(spec=EmailNotificationService)

    def tearDown(self):
        """Очистка после каждого теста."""
        self.db.close()

    def test_1_integration_cache_miss_valid_triangle(self):
        """Интеграционный тест: Данные НЕТ в БД. Валидный треугольник (3 4 5)."""
        mock_ui = MagicMock()
        mock_ui.get_input.return_value = "3 4 5"

        controller = TriangleController(self.calc, self.db, mock_ui, self.ext_service)
        result = controller.run()

        self.assertEqual(result, "Треугольник существует. Тип: прямоугольный")

        db_record = self.db.get(3.0, 4.0, 5.0)
        self.assertIsNotNone(db_record)
        self.assertEqual(db_record[3], "прямоугольный")
        self.assertIsNone(db_record[4])

        self.ext_service.send_data.assert_called_once_with(result)

    def test_2_integration_cache_hit(self):
        """Интеграционный тест: Данные ЕСТЬ в БД."""
        mock_ui = MagicMock()
        mock_ui.get_input.return_value = "5 5 5"

        self.db.add(5.0, 5.0, 5.0, "равносторонний", None)

        controller = TriangleController(self.calc, self.db, mock_ui, self.ext_service)
        self.calc.calculate = MagicMock(wraps=self.calc.calculate)

        result = controller.run()

        self.assertEqual(result, "Треугольник существует. Тип: равносторонний")
        self.calc.calculate.assert_not_called()
        self.ext_service.send_data.assert_called_once()

    def test_3_integration_invalid_triangle(self):
        """Интеграционный тест: Ввод чисел, которые не образуют треугольник (1 2 3)."""
        mock_ui = MagicMock()
        mock_ui.get_input.return_value = "1 2 3"

        controller = TriangleController(self.calc, self.db, mock_ui, self.ext_service)
        result = controller.run()

        self.assertIn("Ошибка", result)
        self.assertIn("не существует", result)

        db_record = self.db.get(1.0, 2.0, 3.0)
        self.assertIsNotNone(db_record)
        self.assertEqual(db_record[3], "не треугольник")
        self.assertEqual(db_record[4], "Треугольник с такими сторонами не существует")

    def test_4_database_operations(self):
        """Интеграционный тест для класса БД."""
        self.db.add(7.0, 7.0, 7.0, "равносторонний", None)
        record = self.db.get(7.0, 7.0, 7.0)
        self.assertEqual(record[3], "равносторонний")
        self.db.delete(7.0, 7.0, 7.0)
        record_after_delete = self.db.get(7.0, 7.0, 7.0)
        self.assertIsNone(record_after_delete)

    @patch('builtins.input', return_value="8 8 10")
    def test_5_user_input_mocking(self):
        """Тест изоляции модуля ввода."""
        ui = ConsoleUserInput()
        result = ui.get_input()
        self.assertEqual(result, "8 8 10")


if __name__ == '__main__':
    unittest.main()