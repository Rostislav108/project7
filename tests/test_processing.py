"""Тесты функций обработки списка операций."""

from src.processing import filter_by_state, sort_by_date


def test_filter_by_state(transactions) -> None:
    """Проверяет фильтрацию операций по статусу EXECUTED."""
    result = filter_by_state(transactions)
    assert all(item["state"] == "EXECUTED" for item in result)
    assert len(result) == 2


def test_filter_by_state_custom(transactions) -> None:
    """Проверяет фильтрацию операций по произвольному статусу."""
    result = filter_by_state(transactions, state="CANCELED")
    assert len(result) == 1
    assert result[0]["id"] == 2


def test_filter_by_state_returns_new_list(transactions) -> None:
    """Проверяет, что исходный список не изменяется."""
    original = transactions.copy()
    filter_by_state(transactions)
    assert transactions == original


def test_sort_by_date_descending(transactions) -> None:
    """Проверяет сортировку от новых к старым по умолчанию."""
    result = sort_by_date(transactions)
    dates = [item["date"] for item in result]
    assert dates == sorted(dates, reverse=True)


def test_sort_by_date_ascending(transactions) -> None:
    """Проверяет сортировку от старых к новым."""
    result = sort_by_date(transactions, descending=False)
    dates = [item["date"] for item in result]
    assert dates == sorted(dates)
