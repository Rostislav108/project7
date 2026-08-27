"""Модуль для конвертации валют в рубли через внешний API."""

import os
from typing import Any, Dict

import requests

API_URL = "https://api.apilayer.com/exchangerates_data/convert"


def convert_to_rubles(transaction: Dict[str, Any]) -> float:
    """Возвращает сумму транзакции в рублях.

    Args:
        transaction: Словарь с данными о транзакции.

    Returns:
        Сумма операции в рублях (float). Для валют USD и EUR выполняется
        конвертация через внешний API.
    """
    amount = float(transaction["operationAmount"]["amount"])
    currency = transaction["operationAmount"]["currency"]["code"]
    if currency == "RUB":
        return amount
    rate = _get_exchange_rate(currency)
    return round(amount * rate, 2)


def _get_exchange_rate(currency: str) -> float:
    """Возвращает курс валюты к рублю через внешний API.

    Args:
        currency: Код валюты (например, USD или EUR).

    Returns:
        Текущий курс валюты к рублю.
    """
    api_key = os.getenv("EXCHANGE_RATES_API_KEY")
    headers = {"apikey": api_key}
    params: Any = {"to": "RUB", "from": currency, "amount": 1}
    response = requests.get(API_URL, params=params, headers=headers)
    return float(response.json()["result"])
