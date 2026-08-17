# Банковский виджет

Проект для маскирования номеров карт и счетов, а также обработки
списков банковских операций.

## Структура проекта

```
bank/
├── src/
│   ├── masks.py        # маскирование карт и счетов
│   ├── widget.py       # mask_account_card, get_date
│   └── processing.py   # filter_by_state, sort_by_date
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
- `sort_by_date` — сортировка операций по дате.

В тестах используются фикстуры (`conftest.py`) и параметризация
(`@pytest.mark.parametrize`).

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

## Модуль generators

Модуль содержит функции-генераторы для работы с большими массивами
данных транзакций.

### filter_by_currency(transactions, currency)

Возвращает итератор транзакций, валюта которых соответствует заданной.

```python
usd_transactions = filter_by_currency(transactions, "USD")
for _ in range(2):
    print(next(usd_transactions))
```

### transaction_descriptions(transactions)

Возвращает описания операций по очереди.

```python
descriptions = transaction_descriptions(transactions)
for _ in range(5):
    print(next(descriptions))
```

### card_number_generator(start, stop)

Генерирует номера банковских карт в формате XXXX XXXX XXXX XXXX
в заданном диапазоне.

```python
for card_number in card_number_generator(1, 5):
    print(card_number)
```
