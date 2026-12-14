from calculator import TriangleCalculator
from database import TriangleDatabase
from user_input import UserInputInterface
from external import ExternalServiceInterface


class TriangleController:
    """Контроллер, реализующий сквозную бизнес-логику."""
    def __init__(self, calculator, database, user_input, external_service):
        self.calculator = calculator
        self.database = database
        self.user_input = user_input
        self.external_service = external_service

    def run(self):
        # 1. Запрос данных у пользователя
        raw_data = self.user_input.get_input()
        parts = raw_data.split()

        if len(parts) != 3:
            error_msg = "Ошибка формата: введите ровно три числа."
            self.external_service.send_data(error_msg)
            return error_msg

        a_str, b_str, c_str = parts

        # 2. Проверка наличия в БД
        try:
            a, b, c = float(a_str), float(b_str), float(c_str)
        except ValueError:
            tri_type, error_msg, _ = self.calculator.calculate(a_str, b_str, c_str)
            self.external_service.send_data(f"Ошибка: {error_msg}")
            return f"Ошибка: {error_msg}"

        record = self.database.get(a, b, c)

        if record:
            tri_type, error_msg = record[3], record[4]
        else:
            tri_type, error_msg, _ = self.calculator.calculate(a_str, b_str, c_str)
            self.database.add(a, b, c, tri_type, error_msg)

        # 3. Формирование и отправка результата
        if error_msg:
            result = f"Ошибка: {error_msg}"
        else:
            result = f"Треугольник существует. Тип: {tri_type}"

        self.external_service.send_data(result)

        # 4. Возврат результата
        return result