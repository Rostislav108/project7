"""Тесты функций модуля file_utils."""

from unittest.mock import Mock, patch

import pandas as pd

from src.file_utils import read_transactions_csv, read_transactions_excel

CSV_PATH = "data/transactions.csv"
EXCEL_PATH = "data/transactions_excel.xlsx"


@patch("src.file_utils.pd.read_csv")
def test_read_transactions_csv(mock_read_csv: Mock) -> None:
    """Возвращает список словарей из CSV-файла."""
    mock_read_csv.return_value = pd.DataFrame(
        [
            {"id": 1, "description": "Перевод организации"},
            {"id": 2, "description": "Открытие вклада"},
        ]
    )

    result = read_transactions_csv(CSV_PATH)

    mock_read_csv.assert_called_once_with(CSV_PATH)
    assert result == [
        {"id": 1, "description": "Перевод организации"},
        {"id": 2, "description": "Открытие вклада"},
    ]


@patch("src.file_utils.pd.read_csv")
def test_read_transactions_csv_empty(mock_read_csv: Mock) -> None:
    """Возвращает пустой список, если в CSV-файле нет данных."""
    mock_read_csv.return_value = pd.DataFrame()

    result = read_transactions_csv(CSV_PATH)

    assert result == []


@patch("src.file_utils.pd.read_excel")
def test_read_transactions_excel(mock_read_excel: Mock) -> None:
    """Возвращает список словарей из Excel-файла."""
    mock_read_excel.return_value = pd.DataFrame(
        [
            {"id": 1, "description": "Перевод организации"},
            {"id": 2, "description": "Открытие вклада"},
        ]
    )

    result = read_transactions_excel(EXCEL_PATH)

    mock_read_excel.assert_called_once_with(EXCEL_PATH)
    assert result == [
        {"id": 1, "description": "Перевод организации"},
        {"id": 2, "description": "Открытие вклада"},
    ]


@patch("src.file_utils.pd.read_excel")
def test_read_transactions_excel_empty(mock_read_excel: Mock) -> None:
    """Возвращает пустой список, если в Excel-файле нет данных."""
    mock_read_excel.return_value = pd.DataFrame()

    result = read_transactions_excel(EXCEL_PATH)

    assert result == []


def test_read_transactions_csv_from_real_file() -> None:
    """Читает реальный CSV-файл из папки data."""
    result = read_transactions_csv(CSV_PATH)

    assert isinstance(result, list)
    assert len(result) == 8
    assert result[0]["description"] == "Перевод организации"


def test_read_transactions_excel_from_real_file() -> None:
    """Читает реальный Excel-файл из папки data."""
    result = read_transactions_excel(EXCEL_PATH)

    assert isinstance(result, list)
    assert len(result) == 8
    assert result[0]["description"] == "Перевод организации"
