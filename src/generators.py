"""Модуль с функциями-генераторами для работы с транзакциями."""

from typing import Any, Dict, Generator, Iterator, List


def filter_by_currency(
    transactions: List[Dict[str, Any]], currency: str
) -> Iterator[Dict[str, Any]]:
    """Возвращает итератор транзакций в заданной валюте.

    Args:
        transactions: Список словарей с данными о транзакциях.
        currency: Код валюты для фильтрации (например, "USD").

    Returns:
        Итератор, поочередно выдающий транзакции в заданной валюте.
    """
    for transaction in transactions:
        operation_amount = transaction.get("operationAmount", {})
        operation_currency = operation_amount.get("currency", {}).get("code")
        if operation_currency == currency:
            yield transaction


def transaction_descriptions(
    transactions: List[Dict[str, Any]]
) -> Generator[str, None, None]:
    """Возвращает описания операций транзакций по очереди.

    Args:
        transactions: Список словарей с данными о транзакциях.

    Returns:
        Генератор строк с описаниями операций.
    """
    for transaction in transactions:
        yield transaction.get("description", "")


def card_number_generator(
    start: int, stop: int
) -> Generator[str, None, None]:
    """Генерирует номера карт в формате XXXX XXXX XXXX XXXX.

    Args:
        start: Начальное значение диапазона (включительно).
        stop: Конечное значение диапазона (включительно).

    Returns:
        Генератор отформатированных номеров карт.
    """
    for number in range(start, stop + 1):
        digits = f"{number:016d}"
        yield " ".join(digits[i:i + 4] for i in range(0, 16, 4))
