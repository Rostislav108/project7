"""Модуль для генерации JSON-ответов для веб-страниц."""

import json
from typing import Any

import requests

from src.utils import (
    filter_by_period,
    get_greeting,
    get_period,
    parse_date,
    read_transactions_excel,
    read_user_settings,
)

CURRENCY_API_URL = "https://www.cbr-xml-daily.ru/daily_json.js"
STOCK_API_URL = "https://stooq.com/q/l/?s={symbol}.us&f=sd2t2ohlcv&h&e=csv"
TRANSFER_CATEGORIES = {"Наличные", "Переводы"}
TOP_CATEGORIES_COUNT = 7
TOP_TRANSACTIONS_COUNT = 5


def get_currency_rates(currencies: list[str]) -> list[dict[str, Any]]:
    """Возвращает курсы валют к рублю через API Центробанка.

    Args:
        currencies: список кодов валют, например ["USD", "EUR"].

    Returns:
        Список словарей вида {"currency": "USD", "rate": 73.21}.
        Пустой список, если API недоступно.
    """
    try:
        response = requests.get(CURRENCY_API_URL, timeout=10)
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError):
        return []

    rates = []
    for currency in currencies:
        valute = data.get("Valute", {}).get(currency)
        if valute and "Value" in valute:
            rates.append({"currency": currency, "rate": round(float(valute["Value"]), 2)})
    return rates


def get_stock_prices(stocks: list[str]) -> list[dict[str, Any]]:
    """Возвращает цены акций через публичный API.

    Args:
        stocks: список тикеров, например ["AAPL", "TSLA"].

    Returns:
        Список словарей вида {"stock": "AAPL", "price": 150.12}.
        Пустой список, если API недоступно.
    """
    prices = []
    for stock in stocks:
        try:
            response = requests.get(STOCK_API_URL.format(symbol=stock.lower()), timeout=10)
            response.raise_for_status()
            rows = response.text.strip().splitlines()
            price = float(rows[1].split(",")[6])
        except (requests.RequestException, ValueError, IndexError):
            continue
        if price > 0:
            prices.append({"stock": stock, "price": round(price, 2)})
    return prices


def _format_date(value: Any) -> str:
    """Преобразует дату транзакции в формат dd.mm.yyyy."""
    return parse_date(str(value)).strftime("%d.%m.%Y")


def _cards_summary(transactions: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Считает расходы и кешбэк по каждой карте."""
    totals: dict[str, float] = {}
    for transaction in transactions:
        card = transaction.get("Номер карты")
        amount = transaction.get("Сумма платежа")
        if not card or amount is None or float(amount) >= 0:
            continue
        totals[str(card)] = totals.get(str(card), 0.0) + abs(float(amount))

    return [
        {
            "last_digits": card.lstrip("*"),
            "total_spent": round(total, 2),
            "cashback": round(total / 100, 2),
        }
        for card, total in totals.items()
    ]


def _top_transactions(transactions: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Возвращает топ-5 транзакций по сумме платежа."""
    expenses = [
        item for item in transactions
        if item.get("Сумма платежа") is not None and float(item["Сумма платежа"]) < 0
    ]
    expenses.sort(key=lambda item: abs(float(item["Сумма платежа"])), reverse=True)

    return [
        {
            "date": _format_date(item["Дата операции"]),
            "amount": round(abs(float(item["Сумма платежа"])), 2),
            "category": item.get("Категория"),
            "description": item.get("Описание"),
        }
        for item in expenses[:TOP_TRANSACTIONS_COUNT]
    ]


def main_page(date_time: str) -> str:
    """Формирует JSON-ответ для страницы «Главная».

    Args:
        date_time: дата и время в формате YYYY-MM-DD HH:MM:SS.

    Returns:
        JSON-строка с приветствием, картами, топ-транзакциями,
        курсами валют и ценами акций.
    """
    moment = parse_date(date_time)
    start, end = get_period(moment, "M")
    transactions = filter_by_period(read_transactions_excel(), start, end)
    settings = read_user_settings()

    result = {
        "greeting": get_greeting(moment),
        "cards": _cards_summary(transactions),
        "top_transactions": _top_transactions(transactions),
        "currency_rates": get_currency_rates(settings.get("user_currencies", [])),
        "stock_prices": get_stock_prices(settings.get("user_stocks", [])),
    }
    return json.dumps(result, ensure_ascii=False, indent=4)


def _group_by_category(transactions: list[dict[str, Any]]) -> dict[str, float]:
    """Группирует суммы транзакций по категориям."""
    grouped: dict[str, float] = {}
    for transaction in transactions:
        category = str(transaction.get("Категория") or "Остальное")
        amount = float(transaction.get("Сумма платежа") or 0)
        grouped[category] = grouped.get(category, 0.0) + abs(amount)
    return grouped


def events_page(date_time: str, period: str = "M") -> str:
    """Формирует JSON-ответ для страницы «События».

    Args:
        date_time: дата и время в формате YYYY-MM-DD HH:MM:SS.
        period: диапазон данных: W, M, Y или ALL.

    Returns:
        JSON-строка с расходами, переводами и наличными,
        поступлениями, курсами валют и ценами акций.
    """
    moment = parse_date(date_time)
    start, end = get_period(moment, period)
    transactions = filter_by_period(read_transactions_excel(), start, end)
    settings = read_user_settings()

    expenses = [item for item in transactions if float(item.get("Сумма платежа") or 0) < 0]
    incomes = [item for item in transactions if float(item.get("Сумма платежа") or 0) > 0]

    by_category = _group_by_category(expenses)
    transfers_and_cash: list[dict[str, Any]] = [
        {"category": category, "amount": round(amount)}
        for category, amount in by_category.items()
        if category in TRANSFER_CATEGORIES
    ]
    transfers_and_cash.sort(key=lambda item: item["amount"], reverse=True)

    main_categories = sorted(
        ((category, amount) for category, amount in by_category.items()
         if category not in TRANSFER_CATEGORIES),
        key=lambda item: item[1],
        reverse=True,
    )
    main_expenses = [
        {"category": category, "amount": round(amount)}
        for category, amount in main_categories[:TOP_CATEGORIES_COUNT]
    ]
    rest_amount = sum(amount for _, amount in main_categories[TOP_CATEGORIES_COUNT:])
    if rest_amount > 0:
        main_expenses.append({"category": "Остальное", "amount": round(rest_amount)})

    income_by_category = _group_by_category(incomes)
    income_main = [
        {"category": category, "amount": round(amount)}
        for category, amount in sorted(
            income_by_category.items(), key=lambda item: item[1], reverse=True
        )
    ]

    result = {
        "expenses": {
            "total_amount": round(sum(abs(float(item["Сумма платежа"])) for item in expenses)),
            "main": main_expenses,
        },
        "transfers_and_cash": transfers_and_cash,
        "income": {
            "total_amount": round(sum(float(item["Сумма платежа"]) for item in incomes)),
            "main": income_main,
        },
        "currency_rates": get_currency_rates(settings.get("user_currencies", [])),
        "stock_prices": get_stock_prices(settings.get("user_stocks", [])),
    }
    return json.dumps(result, ensure_ascii=False, indent=4)
