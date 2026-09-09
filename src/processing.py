"""Модуль с функциями обработки списков банковских операций."""

import re
from collections import Counter
from typing import Any, Dict, List


def filter_by_state(
    transactions: List[Dict[str, Any]], state: str = "EXECUTED"
) -> List[Dict[str, Any]]:
    """Возвращает список операций с указанным статусом.

    Args:
        transactions: список словарей с банковскими операциями.
        state: статус, по которому фильтруем (по умолчанию EXECUTED).

    Returns:
        Новый список операций с заданным статусом.
    """
    return [item for item in transactions if item.get("state") == state]


def sort_by_date(
    transactions: List[Dict[str, Any]], descending: bool = True
) -> List[Dict[str, Any]]:
    """Сортирует список операций по дате.

    Args:
        transactions: список словарей с банковскими операциями.
        descending: True — сначала новые (по умолчанию),
            False — сначала старые.

    Returns:
        Новый список операций, отсортированный по дате.
    """
    return sorted(
        transactions, key=lambda item: item["date"], reverse=descending
    )


def process_bank_search(data: list[dict], search: str) -> list[dict]:
    """Возвращает операции, в описании которых встречается искомая строка.

    Args:
        data: список словарей с банковскими операциями.
        search: строка, которую нужно найти в поле description.

    Returns:
        Список операций, у которых в описании есть искомая строка.
    """
    pattern = re.compile(re.escape(search), re.IGNORECASE)
    return [item for item in data if pattern.search(str(item.get("description", "")))]


def process_bank_operations(data: list[dict], categories: list[str]) -> dict[str, int]:
    """Подсчитывает количество операций по каждой категории.

    Args:
        data: список словарей с банковскими операциями.
        categories: список категорий (значений поля description).

    Returns:
        Словарь, в котором ключи — названия категорий, а значения —
        количество операций в каждой категории.
    """
    description_counts = Counter(str(item.get("description", "")) for item in data)
    return {category: description_counts.get(category, 0) for category in categories}
