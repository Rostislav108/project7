"""Модуль сервисов: кешбэк, инвесткопилка, поиск по описаниям."""

import json
import math
import re
from typing import Any

from src.utils import parse_date

CASHBACK_RATE = 0.05
PHONE_PATTERN = re.compile(
    r"(?:\+7|8)[\s\-]?\(?\d{3}\)?[\s\-]?\d{3}[\s\-]?\d{2}[\s\-]?\d{2}"
    r"|(?:\+7|8)[\s\-]?\(?\d{3}\)?[\s\-]?\d{2}[\s\-]?\d{2}[\s\-]?\d{2}"
)
PERSON_PATTERN = re.compile(r"[А-ЯЁ][а-яё]+\s[А-ЯЁ]\.")


def cashback_categories(
    data: list[dict[str, Any]], year: int, month: int
) -> str:
    """Считает потенциальный кешбэк по категориям за указанный месяц.

    Args:
        data: список словарей с транзакциями.
        year: год анализа.
        month: месяц анализа.

    Returns:
        JSON-строка вида {"Категория": сумма кешбэка}.
    """
    categories: dict[str, float] = {}
    for transaction in data:
        try:
            moment = parse_date(str(transaction.get("Дата операции", "")))
        except ValueError:
            continue
        if moment.year != year or moment.month != month:
            continue
        amount = transaction.get("Сумма операции")
        if amount is None or float(amount) >= 0:
            continue
        category = str(transaction.get("Категория") or "Остальное")
        categories[category] = categories.get(category, 0.0) + abs(float(amount))

    result = {
        category: round(amount * CASHBACK_RATE)
        for category, amount in sorted(
            categories.items(), key=lambda item: item[1], reverse=True
        )
    }
    return json.dumps(result, ensure_ascii=False, indent=4)


def investment_bank(month: str, transactions: list[dict[str, Any]], limit: int) -> float:
    """Считает сумму, которую удалось бы отложить в «Инвесткопилку».

    Args:
        month: месяц в формате YYYY-MM.
        transactions: список словарей с транзакциями.
        limit: предел округления суммы операции.

    Returns:
        Сумма, отложенная за месяц, округлённая до копеек.
    """
    total = 0.0
    for transaction in transactions:
        try:
            moment = parse_date(str(transaction.get("Дата операции", "")))
        except ValueError:
            continue
        if moment.strftime("%Y-%m") != month:
            continue
        amount = transaction.get("Сумма операции")
        if amount is None or float(amount) >= 0:
            continue
        spent = abs(float(amount))
        rounded = math.ceil(spent / limit) * limit
        total += rounded - spent
    return round(total, 2)


def simple_search(transactions: list[dict[str, Any]], query: str) -> str:
    """Ищет транзакции по подстроке в описании или категории.

    Args:
        transactions: список словарей с транзакциями.
        query: строка поиска.

    Returns:
        JSON-строка со списком найденных транзакций.
    """
    query_lower = query.lower()
    found = [
        transaction for transaction in transactions
        if query_lower in str(transaction.get("Описание", "")).lower()
        or query_lower in str(transaction.get("Категория", "")).lower()
    ]
    return json.dumps(found, ensure_ascii=False, indent=4, default=str)


def search_by_phones(transactions: list[dict[str, Any]]) -> str:
    """Ищет транзакции, содержащие в описании мобильные номера.

    Args:
        transactions: список словарей с транзакциями.

    Returns:
        JSON-строка со списком найденных транзакций.
    """
    found = [
        transaction for transaction in transactions
        if PHONE_PATTERN.search(str(transaction.get("Описание", "")))
    ]
    return json.dumps(found, ensure_ascii=False, indent=4, default=str)


def search_person_transfers(transactions: list[dict[str, Any]]) -> str:
    """Ищет переводы физическим лицам.

    Args:
        transactions: список словарей с транзакциями.

    Returns:
        JSON-строка с переводами, в описании которых есть имя
        и первая буква фамилии с точкой.
    """
    found = [
        transaction for transaction in transactions
        if transaction.get("Категория") == "Переводы"
        and PERSON_PATTERN.search(str(transaction.get("Описание", "")))
    ]
    return json.dumps(found, ensure_ascii=False, indent=4, default=str)
