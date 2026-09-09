"""Модуль main — пользовательский интерфейс программы."""

import json
from pathlib import Path
from typing import Any

from src.file_utils import read_transactions_csv, read_transactions_excel
from src.processing import filter_by_state, process_bank_search, sort_by_date
from src.widget import get_date, mask_account_card

VALID_STATUSES = ("EXECUTED", "CANCELED", "PENDING")
DATA_DIR = Path(__file__).resolve().parent / "data"
JSON_FILE = DATA_DIR / "operations.json"
CSV_FILE = DATA_DIR / "transactions.csv"
EXCEL_FILE = DATA_DIR / "transactions_excel.xlsx"


def _read_json(file_path: Path) -> list[dict]:
    """Возвращает список транзакций из JSON-файла."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
    return data if isinstance(data, list) else []


def _normalize_transaction(transaction: dict) -> dict:
    """Приводит транзакцию к единому плоскому виду.

    JSON-файл хранит сумму и валюту во вложенном словаре
    operationAmount, а CSV- и Excel-файлы — в плоских колонках.
    """
    amount = transaction.get("amount")
    currency_code = transaction.get("currency_code")
    operation_amount = transaction.get("operationAmount")
    if isinstance(operation_amount, dict):
        amount = operation_amount.get("amount", amount)
        currency = operation_amount.get("currency")
        if isinstance(currency, dict):
            currency_code = currency.get("code", currency_code)
    return {
        "id": transaction.get("id"),
        "state": transaction.get("state"),
        "date": transaction.get("date", ""),
        "amount": float(amount) if amount is not None else 0.0,
        "currency_code": currency_code,
        "description": transaction.get("description", ""),
        "from": transaction.get("from"),
        "to": transaction.get("to"),
    }


def _ask_yes_no(question: str) -> bool:
    """Задаёт пользователю вопрос, ожидая ответ 'да' или 'нет'."""
    answer = input(f"{question}\nПользователь: ").strip().lower()
    return answer in ("да", "yes", "y", "д", "1")


def _format_currency(code: Any) -> str:
    """Возвращает название валюты для вывода на экран."""
    return "руб." if str(code).upper() == "RUB" else str(code)


def _format_amount(amount: Any) -> str:
    """Форматирует сумму, убирая лишние нули после запятой."""
    return f"{float(amount):.2f}".rstrip("0").rstrip(".")


def _print_transaction(transaction: dict) -> None:
    """Печатает одну транзакцию в удобочитаемом виде."""
    date = get_date(str(transaction.get("date", "")))
    description = transaction.get("description", "")
    from_info = transaction.get("from")
    to_info = transaction.get("to")
    amount = transaction.get("amount")
    currency = _format_currency(transaction.get("currency_code"))

    print(f"{date} {description}")
    if from_info and to_info:
        print(f"{mask_account_card(str(from_info))} -> {mask_account_card(str(to_info))}")
    elif to_info:
        print(mask_account_card(str(to_info)))
    elif from_info:
        print(mask_account_card(str(from_info)))
    else:
        print("Нет данных о счетах")
    print(f"Сумма: {_format_amount(amount)} {currency}")


def _choose_transactions() -> list[dict]:
    """Спрашивает источник данных и возвращает список транзакций."""
    print("Выберите необходимый пункт меню:")
    print("1. Получить информацию о транзакциях из JSON-файла")
    print("2. Получить информацию о транзакциях из CSV-файла")
    print("3. Получить информацию о транзакциях из XLSX-файла")
    choice = input("Пользователь: ").strip()

    if choice == "1":
        print("Для обработки выбран JSON-файл.")
        return [_normalize_transaction(item) for item in _read_json(JSON_FILE)]
    if choice == "2":
        print("Для обработки выбран CSV-файл.")
        return read_transactions_csv(str(CSV_FILE))
    if choice == "3":
        print("Для обработки выбран XLSX-файл.")
        return read_transactions_excel(str(EXCEL_FILE))
    print("Неизвестный пункт меню. Завершение программы.")
    return []


def _filter_by_status(transactions: list[dict]) -> list[dict]:
    """Спрашивает статус и возвращает операции с этим статусом."""
    prompt = (
        "Введите статус, по которому необходимо выполнить фильтрацию.\n"
        "Доступные для фильтровки статусы: EXECUTED, CANCELED, PENDING"
    )
    while True:
        raw_status = input(f"{prompt}\nПользователь: ").strip()
        status = raw_status.upper()
        if status in VALID_STATUSES:
            break
        print(f'Статус операции "{raw_status}" недоступен.')

    filtered = filter_by_state(transactions, status)
    print(f'Операции отфильтрованы по статусу "{status}"')
    return filtered


def _filter_by_word(transactions: list[dict]) -> list[dict]:
    """Спрашивает слово и возвращает операции с ним в описании."""
    word = input("Введите слово для поиска:\nПользователь: ").strip()
    return process_bank_search(transactions, word)


def _print_transactions(transactions: list[dict]) -> None:
    """Печатает итоговый список транзакций."""
    print("Распечатываю итоговый список транзакций...")
    if not transactions:
        print("Не найдено ни одной транзакции, подходящей под ваши условия фильтрации")
        return
    print()
    print(f"Всего банковских операций в выборке: {len(transactions)}")
    for transaction in transactions:
        print()
        _print_transaction(transaction)


def main() -> None:
    """Основная логика программы: диалог с пользователем."""
    print("Привет! Добро пожаловать в программу работы с банковскими транзакциями.")
    transactions = _choose_transactions()
    if not transactions:
        return

    transactions = _filter_by_status(transactions)

    if _ask_yes_no("Отсортировать операции по дате? Да/Нет"):
        order = input("Отсортировать по возрастанию или по убыванию?\nПользователь: ")
        if "возраст" in order.lower():
            transactions = sort_by_date(transactions, descending=False)
        elif "убыв" in order.lower():
            transactions = sort_by_date(transactions, descending=True)

    if _ask_yes_no("Выводить только рублевые транзакции? Да/Нет"):
        transactions = [
            item for item in transactions
            if str(item.get("currency_code", "")).upper() == "RUB"
        ]

    if _ask_yes_no("Отфильтровать список транзакций по определенному слову в описании? Да/Нет"):
        transactions = _filter_by_word(transactions)

    _print_transactions(transactions)


if __name__ == "__main__":
    main()
