"""Модуль с функциями обработки списков банковских операций."""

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
