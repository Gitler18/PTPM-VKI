from abc import ABC, abstractmethod


class ExternalServiceInterface(ABC):
    """Абстрактный базовый класс (интерфейс) для отправки данных."""
    @abstractmethod
    def send_data(self, data: str):
        pass


class EmailNotificationService(ExternalServiceInterface):
    """Имитация отправки данных на email-сервер."""
    def send_data(self, data: str):
        # В реальном проекте здесь был бы запрос к SMTP/API
        print(f"[EMAIL SERVER LOG] Отправлено уведомление: {data}")