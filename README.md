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
│   ├── products.py     # класс Product
│   ├── categories.py   # класс Category
│   └── file_loader.py  # загрузка категорий и товаров из JSON
├── data/               # данные (products.json)
├── tests/              # тесты pytest
├── .flake8             # конфигурация flake8
├── pyproject.toml      # настройки pytest и coverage
└── requirements.txt    # зависимости
```

## Установка

```bash
pip install -r requirements.txt
```

## Классы Product и Category (ООП)

В модуле `src/products.py` описан класс `Product` со свойствами
`name`, `description`, `price`, `quantity`.

В модуле `src/categories.py` — класс `Category` со свойствами
`name`, `description`, `products` (список объектов класса `Product`).

У класса `Category` есть атрибуты класса `category_count`
и `product_count`, которые автоматически увеличиваются при создании
нового объекта и хранят общее количество категорий и товаров.

Дополнительно реализована загрузка данных из JSON: функция
`load_categories_from_json` в `src/file_loader.py` читает файл
`data/products.json` и создаёт объекты классов `Category` и `Product`.

## Тестирование

Проект покрыт автоматическими тестами на **pytest**.

### Что покрыто тестами

- `get_mask_card_number` — маскирование номера карты;
- `get_mask_account` — маскирование номера счёта;
- `mask_account_card` — маскирование номера в строке;
- `get_date` — преобразование даты в формат ДД.ММ.ГГГГ;
- `filter_by_state` — фильтрация операций по статусу;
- `sort_by_date` — сортировка операций по дате;
- `Product` — корректность инициализации товара;
- `Category` — инициализация категории, подсчёт количества категорий
  и товаров;
- `load_categories_from_json` — загрузка категорий и товаров из JSON.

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
