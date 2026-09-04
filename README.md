# Банковский виджет

Проект для маскирования номеров карт и счетов, а также обработки
списков банковских операций.

## Структура проекта

```
bank/
├── src/
│   ├── masks.py        # маскирование карт и счетов
│   ├── widget.py       # mask_account_card, get_date
│   ├── processing.py   # filter_by_state, sort_by_date
│   └── file_utils.py   # чтение транзакций из CSV и Excel
├── data/               # файлы с данными о транзакциях
├── tests/              # тесты pytest
├── .flake8             # конфигурация flake8
├── pyproject.toml      # настройки pytest и coverage
└── requirements.txt    # зависимости
```

## Установка

```bash
pip install -r requirements.txt
```

## Тестирование

Проект покрыт автоматическими тестами на **pytest**.

### Что покрыто тестами

- `get_mask_card_number` — маскирование номера карты;
- `get_mask_account` — маскирование номера счёта;
- `mask_account_card` — маскирование номера в строке;
- `get_date` — преобразование даты в формат ДД.ММ.ГГГГ;
- `filter_by_state` — фильтрация операций по статусу;
- `sort_by_date` — сортировка операций по дате;
- `read_transactions_csv` — чтение транзакций из CSV-файла;
- `read_transactions_excel` — чтение транзакций из Excel-файла.

В тестах используются фикстуры (`conftest.py`), параметризация
(`@pytest.mark.parametrize`), а также `Mock` и `patch` из модуля
`unittest.mock` (при тестировании функций чтения из CSV и Excel).

## Чтение транзакций из CSV и Excel

Источником данных о финансовых транзакциях может быть не только
JSON-файл, но и CSV- или XLSX-файл. За чтение отвечает модуль
`src/file_utils.py` на базе библиотеки `pandas`:

- `read_transactions_csv(file_path)` — читает транзакции из CSV-файла
  и возвращает список словарей;
- `read_transactions_excel(file_path)` — читает транзакции из Excel-файла
  и возвращает список словарей.

Примеры данных лежат в папке `data`:
`data/transactions.csv` и `data/transactions_excel.xlsx`.

### Запуск тестов

```bash
pytest
```

### Покрытие кода тестами

Требуемый уровень покрытия — не менее 80 %.

```bash
pytest --cov=src --cov-report=term-missing
```

Отчёт в формате HTML сохраняется в папку `htmlcov`:

```bash
pytest --cov=src --cov-report=html
```

### Проверка стиля кода (flake8)

```bash
flake8 src tests
```

## CI

В папке `.github/workflows` лежит конфигурация GitHub Actions:
при пуше и pull request выполняются flake8, pytest и сборка отчёта
о покрытии (артефакт `coverage-report`).
