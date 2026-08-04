from typing import List, Dict
from datetime import datetime  # <--- ОБЯЗАТЕЛЬНО ДОБАВЬ ЭТОТ ИМПОРТ!


def main(operations: List[Dict]) -> None:
    """
    Главная функция виджета банковских операций.

    Args:
        operations (List[Dict]): Список словарей-операций,
            полученных из JSON-файла.

    Returns:
        None: Функция выводит результат напрямую в консоль.
    """

    # Фильтрация списка по статусу EXECUTED
    executed_operations = [
        op for op in operations if op.get("state") == "EXECUTED"
    ]

    print("\n📊️ Список последних банковских операций:")

    # Сортировка от новых к старым (reverse=True)
    for operation in sorted(
            executed_operations,
            key=lambda x: datetime.fromisoformat(x["date"]),
            reverse=True,
    ):
        date_str = datetime.fromisoformat(operation["date"]).strftime("%d.%m.%Y %H:%M")
        print(f"Операция #{operation['id']} | {date_str} | {operation['state']}")


if __name__ == "__main__":
    # Тестовые данные для запуска виджета
    # Если у тебя есть реальный JSON-файл, закомментируй загрузку ниже
    from src.processing import TEST_OPERATIONS as OPERATIONS

    # Запускаем главную функцию со списком данных
    main(OPERATIONS)
