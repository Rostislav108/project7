"""Тесты функций модуля views."""

import json
from unittest.mock import Mock, patch

import requests

from src.views import events_page, get_currency_rates, get_stock_prices, main_page

TRANSACTIONS = [
    {"Дата операции": "10.12.2021 10:00:00", "Номер карты": "*7197",
     "Сумма платежа": -1000.0, "Категория": "Супермаркеты", "Описание": "Пятёрочка"},
    {"Дата операции": "11.12.2021 12:00:00", "Номер карты": "*7197",
     "Сумма платежа": -500.0, "Категория": "Фастфуд", "Описание": "KFC"},
    {"Дата операции": "12.12.2021 13:00:00", "Номер карты": "*5091",
     "Сумма платежа": 20000.0, "Категория": "Пополнения", "Описание": "Пополнение_BANK007"},
    {"Дата операции": "13.12.2021 14:00:00", "Номер карты": None,
     "Сумма платежа": -300.0, "Категория": "Переводы", "Описание": "Валерий А."},
]
SETTINGS = {"user_currencies": ["USD"], "user_stocks": ["AAPL"]}


@patch("src.views.get_stock_prices")
@patch("src.views.get_currency_rates")
@patch("src.views.read_user_settings")
@patch("src.views.read_transactions_excel")
def test_main_page(
    mock_read: Mock, mock_settings: Mock, mock_rates: Mock, mock_prices: Mock
) -> None:
    """Формирует корректный JSON для страницы «Главная»."""
    mock_read.return_value = TRANSACTIONS
    mock_settings.return_value = SETTINGS
    mock_rates.return_value = [{"currency": "USD", "rate": 73.21}]
    mock_prices.return_value = [{"stock": "AAPL", "price": 150.12}]

    result = json.loads(main_page("2021-12-15 15:00:00"))

    assert result["greeting"] == "Добрый день"
    assert result["cards"][0]["last_digits"] == "7197"
    assert result["cards"][0]["total_spent"] == 1500.0
    assert result["cards"][0]["cashback"] == 15.0
    assert result["top_transactions"][0]["amount"] == 1000.0
    assert result["currency_rates"] == [{"currency": "USD", "rate": 73.21}]
    assert result["stock_prices"] == [{"stock": "AAPL", "price": 150.12}]


@patch("src.views.get_stock_prices")
@patch("src.views.get_currency_rates")
@patch("src.views.read_user_settings")
@patch("src.views.read_transactions_excel")
def test_events_page(
    mock_read: Mock, mock_settings: Mock, mock_rates: Mock, mock_prices: Mock
) -> None:
    """Формирует корректный JSON для страницы «События»."""
    mock_read.return_value = TRANSACTIONS
    mock_settings.return_value = SETTINGS
    mock_rates.return_value = []
    mock_prices.return_value = []

    result = json.loads(events_page("2021-12-15 15:00:00", "M"))

    assert result["expenses"]["total_amount"] == 1800
    assert {"category": "Супермаркеты", "amount": 1000} in result["expenses"]["main"]
    assert {"category": "Переводы", "amount": 300} in result["transfers_and_cash"]
    assert result["income"]["total_amount"] == 20000


@patch("src.views.requests.get")
def test_get_currency_rates(mock_get: Mock) -> None:
    """Возвращает курсы валют из ответа API."""
    mock_response = Mock()
    mock_response.json.return_value = {"Valute": {"USD": {"Value": 73.21}}}
    mock_get.return_value = mock_response

    rates = get_currency_rates(["USD"])

    assert rates == [{"currency": "USD", "rate": 73.21}]


@patch("src.views.requests.get")
def test_get_currency_rates_error(mock_get: Mock) -> None:
    """Возвращает пустой список при ошибке API."""
    mock_get.side_effect = requests.RequestException("network error")
    assert get_currency_rates(["USD"]) == []


@patch("src.views.requests.get")
def test_get_stock_prices(mock_get: Mock) -> None:
    """Возвращает цены акций из ответа API."""
    mock_response = Mock()
    mock_response.text = (
        "Symbol,Date,Time,Open,High,Low,Close,Volume\n"
        "AAPL.US,2021-12-31,22:00:00,150,152,149,150.12,1000"
    )
    mock_get.return_value = mock_response

    prices = get_stock_prices(["AAPL"])

    assert prices == [{"stock": "AAPL", "price": 150.12}]
