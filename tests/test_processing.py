"""Тесты функций обработки списка операций."""

from src.processing import filter_by_state, process_bank_operations, process_bank_search, sort_by_date

OPERATIONS = [
    {"id": 1, "description": "Перевод организации"},
    {"id": 2, "description": "Перевод с карты на карту"},
    {"id": 3, "description": "Открытие вклада"},
    {"id": 4, "description": "Перевод со счета на счет"},
]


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


def test_process_bank_search_finds_matching() -> None:
    """Возвращает операции, в описании которых есть искомая строка."""
    result = process_bank_search(OPERATIONS, "Перевод")

    assert len(result) == 3
    assert all("Перевод" in item["description"] for item in result)


def test_process_bank_search_case_insensitive() -> None:
    """Ищет строку независимо от регистра."""
    result = process_bank_search(OPERATIONS, "перевод")

    assert len(result) == 3


def test_process_bank_search_no_match() -> None:
    """Возвращает пустой список, если совпадений нет."""
    assert process_bank_search(OPERATIONS, "кредит") == []


def test_process_bank_search_escapes_regex_symbols() -> None:
    """Воспринимает спецсимволы строки поиска буквально."""
    data = [{"id": 1, "description": "Оплата (счет 5)"}]

    result = process_bank_search(data, "(счет")

    assert len(result) == 1


def test_process_bank_operations_counts_categories() -> None:
    """Подсчитывает количество операций по каждой категории."""
    categories = ["Перевод организации", "Открытие вклада", "Кредит"]

    result = process_bank_operations(OPERATIONS, categories)

    assert result == {"Перевод организации": 1, "Открытие вклада": 1, "Кредит": 0}


def test_process_bank_operations_returns_dict_with_all_categories() -> None:
    """Возвращает словарь со всеми переданными категориями."""
    result = process_bank_operations(OPERATIONS, ["Перевод с карты на карту"])

    assert result == {"Перевод с карты на карту": 1}
