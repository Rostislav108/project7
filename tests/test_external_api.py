"""Тесты функций модуля external_api."""

from unittest.mock import Mock, patch

from src.external_api import convert_to_rubles


def test_convert_rub() -> None:
    """Возвращает сумму в рублях без обращения к API."""
    transaction = {
        "operationAmount": {
            "amount": "1000.50",
            "currency": {"code": "RUB"},
        }
    }
    assert convert_to_rubles(transaction) == 1000.5


@patch("src.external_api.requests.get")
def test_convert_usd(mock_get) -> None:
    """Конвертирует USD в рубли через API."""
    mock_response = Mock()
    mock_response.json.return_value = {"result": 92.5}
    mock_get.return_value = mock_response

    transaction = {
        "operationAmount": {
            "amount": "10",
            "currency": {"code": "USD"},
        }
    }
    assert convert_to_rubles(transaction) == 925.0


@patch("src.external_api.requests.get")
def test_convert_eur(mock_get) -> None:
    """Конвертирует EUR в рубли через API."""
    mock_response = Mock()
    mock_response.json.return_value = {"result": 100.0}
    mock_get.return_value = mock_response

    transaction = {
        "operationAmount": {
            "amount": "5",
            "currency": {"code": "EUR"},
        }
    }
    assert convert_to_rubles(transaction) == 500.0
