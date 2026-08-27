"""Модуль для чтения данных о финансовых транзакциях из JSON-файла."""

import json
from typing import List


def read_transactions(file_path: str) -> List[dict]:
    """Возвращает список транзакций из JSON-файла.

    Args:
        file_path: Путь к JSON-файлу с данными о транзакциях.

    Returns:
        Список словарей с данными о транзакциях. Пустой список,
        если файл пуст, содержит не список или не найден.
    """
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
    if not isinstance(data, list):
        return []
    return data
