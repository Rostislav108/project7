# Приложение для анализа банковских операций

Курсовой проект: приложение анализирует транзакции из Excel-файла,
генерирует JSON-данные для веб-страниц, предоставляет сервисы
и формирует отчёты.

## Структура проекта

```
src/
├── __init__.py
├── utils.py       # чтение данных, работа с датами и настройками
├── main.py        # демонстрация работы приложения
├── views.py       # JSON-ответы для веб-страниц (Главная, События)
├── services.py    # сервисы: кешбэк, инвесткопилка, поиск
└── reports.py     # отчёты: траты по категории, дням недели, типу дня
data/
└── operations.xlsx  # данные о транзакциях
tests/
├── test_utils.py
├── test_views.py
├── test_services.py
└── test_reports.py
user_settings.json   # настройки валют и акций пользователя
```

## Установка

```bash
pip install -r requirements.txt
```

## Запуск

```bash
python -m src.main
```

## Возможности

### Веб-страницы (`src/views.py`)

- `main_page(date_time)` — JSON для страницы **«Главная»**: приветствие
  по времени суток, расходы и кешбэк по картам, топ-5 транзакций,
  курсы валют и цены акций из `user_settings.json`;
- `events_page(date_time, period)` — JSON для страницы **«События»**:
  расходы (общая сумма, топ-7 категорий + «Остальное»),
  «Переводы и наличные», поступления, курсы валют и цены акций.
  Период: `W` — неделя, `M` — месяц (по умолчанию), `Y` — год, `ALL` — всё.

Данные для страниц берутся с начала месяца, на который выпадает
входящая дата, по саму дату.

### Сервисы (`src/services.py`)

- `cashback_categories(data, year, month)` — выгодные категории
  повышенного кешбэка (ставка 5 %) за указанный месяц;
- `investment_bank(month, transactions, limit)` — сумма, которую
  удалось бы отложить в «Инвесткопилку» за счёт округления трат;
- `simple_search(transactions, query)` — поиск транзакций по подстроке
  в описании или категории (без учёта регистра);
- `search_by_phones(transactions)` — поиск транзакций с мобильными
  номерами в описании;
- `search_person_transfers(transactions)` — поиск переводов
  физическим лицам.

### Отчёты (`src/reports.py`)

- `report_to_file(filename=None)` — декоратор, записывающий результат
  отчёта в файл (в папку `reports`);
- `spending_by_category(transactions, category, date)` — траты по
  заданной категории за последние три месяца;
- `spending_by_weekday(transactions, date)` — средние траты по дням недели;
- `spending_by_workday(transactions, date)` — средние траты в рабочий
  и выходной день.

## Тестирование

Проект покрыт автоматическими тестами на **pytest**.

```bash
pytest
```

Покрытие кода:

```bash
pytest --cov=src --cov-report=term-missing
```

## Проверка стиля кода

```bash
flake8 src tests
isort --check-only src tests
mypy src
```
