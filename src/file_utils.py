"""Модуль для чтения финансовых транзакций из CSV- и Excel-файлов."""

import pandas as pd


def read_transactions_csv(file_path: str) -> list[dict]:
    """Возвращает список транзакций из CSV-файла.

    Args:
        file_path: путь к CSV-файлу с данными о транзакциях.

    Returns:
        Список словарей с данными о транзакциях.
    """
    transactions = pd.read_csv(file_path)
    return transactions.to_dict(orient="records")


def read_transactions_excel(file_path: str) -> list[dict]:
    """Возвращает список транзакций из Excel-файла.

    Args:
        file_path: путь к XLSX-файлу с данными о транзакциях.

    Returns:
        Список словарей с данными о транзакциях.
    """
    transactions = pd.read_excel(file_path)
    return transactions.to_dict(orient="records")
