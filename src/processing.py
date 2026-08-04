from datetime import datetime  # Импорт необходим для парсинга дат
from typing import List, Dict


def filter_by_status(
        operations: list[dict],  # <--- Исправлено название параметра
        state: str = "EXECUTED",
) -> List[Dict]:
    """
    Фильтрует список банковских операций по значению статуса.

    Args:
        operations (list[dict]): Список словарей-операций.
            Пример структуры операции: {"id": int, "date": str, "state": str}.
        state (str, optional): Статус операции ("EXECUTED", "CANCELED").

    Returns:
        List[Dict]: Отфильтрованный список.
    """  # <--- Добавлен docstring!

    return [op for op in operations if op.get("state") == state]


def sort_by_date(
        operations: list[dict],
        reverse: bool = False,
) -> List[Dict]:
    """
    Сортирует список банковских операций по дате.

    Args:
        operations (list[dict]): Список словарей-операций.
            Дата должна быть в формате ISO8601 с микросекундами
            (например, "2023-09-14T17:12:16.123456").
        reverse (bool, optional): Порядок сортировки.
            False — от старых к новым.
            True — от новых к старым.

    Returns:
        List[Dict]: Отсортированный список.
    """

    def _extract_datetime(op):
        date_str = op.get("date")
        try:
            # Метод fromisoformat сам игнорирует микросекунды.
            return datetime.fromisoformat(date_str)
        except ValueError:
            # Если дата не валидна или отсутствует, ставим её в конец списка.
            return datetime.min

    return sorted(operations, key=_extract_datetime, reverse=reverse)


# Тестовые операции для проверки работы фильтров и сортировок.
TEST_OPERATIONS = [
    {"id": 1, "date": "2023-09-14T17:12:16.123456", "state": "EXECUTED"},
    {"id": 2, "date": "2023-09-14T17:12:16.123456", "state": "CANCELED"},
    {"id": 3, "date": "2023-07-11T12:16:19.716081", "state": "EXECUTED"},
    {"id": 4, "date": "2023-08-07T11:12:19.123456", "state": "EXECUTED"}
]
