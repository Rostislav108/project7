"""Модуль main — демонстрация работы приложения анализа транзакций."""

import pandas as pd

from src.reports import spending_by_category, spending_by_weekday, spending_by_workday
from src.services import cashback_categories, investment_bank, search_by_phones, search_person_transfers, simple_search
from src.utils import read_transactions_excel
from src.views import events_page, main_page

DEMO_DATE = "2021-12-31 15:00:00"


def main() -> None:
    """Запускает демонстрацию всех функций проекта."""
    transactions = read_transactions_excel()

    print("=== Страница «Главная» ===")
    print(main_page(DEMO_DATE))

    print("=== Страница «События» ===")
    print(events_page(DEMO_DATE, "M"))

    print("=== Выгодные категории повышенного кешбэка ===")
    print(cashback_categories(transactions, 2021, 12))

    print("=== Инвесткопилка ===")
    print(investment_bank("2021-12", transactions, 50))

    print("=== Простой поиск ===")
    print(simple_search(transactions, "Пятёрочка")[:500])

    print("=== Поиск по телефонным номерам ===")
    print(search_by_phones(transactions)[:500])

    print("=== Поиск переводов физическим лицам ===")
    print(search_person_transfers(transactions)[:500])

    frame = pd.DataFrame(transactions)
    print("=== Траты по категории ===")
    print(spending_by_category(frame, "Супермаркеты", "2021-12-31"))

    print("=== Траты по дням недели ===")
    print(spending_by_weekday(frame, "2021-12-31"))

    print("=== Траты в рабочий/выходной день ===")
    print(spending_by_workday(frame, "2021-12-31"))


if __name__ == "__main__":
    main()
