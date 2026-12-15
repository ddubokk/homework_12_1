# Виджет банковских операций

Учебный Python-проект для обработки и безопасного отображения банковских данных. Программа умеет маскировать номера карт и счетов, форматировать даты, фильтровать и сортировать списки банковских операций, обрабатывать массивы транзакций с помощью генераторов, логировать выполнение функций через декораторы и стандартный модуль `logging`, загружать операции из JSON-файлов и конвертировать валюты через внешний API.

## Содержание
- [Технологии](#технологии)
- [Установка и запуск](#установка-и-запуск)
- [Описание модулей](#описание-модулей)
- [Примеры использования](#примеры-использования)
- [Тестирование](#тестирование)
- [Что выполнено](#что-выполнено)
- [Автор](#автор)

## Технологии
- **Python 3.13+**
- **Poetry** — управление зависимостями и виртуальным окружением
- **Logging** — запись событий и ошибок работы модулей в `.log`-файлы
- **Requests** — выполнение HTTP-запросов к внешнему API конвертации валют
- **Python-dotenv** — загрузка переменных окружения из файла `.env`
- **Pytest** и **Pytest-cov** — модульное тестирование (`Mock`, `patch`, фикстуры, параметризация) и анализ покрытия кода
- **Flake8**, **Mypy**, **Black**, **Isort** — проверка стиля кода, форматирование и статическая типизация

## Установка и запуск

1. Скопируйте репозиторий к себе на компьютер:
```bash
git clone https://github.com/ddubokk/homework_12_2
cd homework_12_2
```

2. Установите зависимости через Poetry:
```bash
poetry install
```

3. Настройте переменные окружения:
   - Создайте в корне проекта файл `.env` по образцу `.env.example`.
   - Укажите ваш API-ключ от сервиса [Exchange Rates Data API](https://apilayer.com):
   ```env
   API_KEY=your_api_key_here
   ```

4. Запустите демонстрационный скрипт из корня проекта:
```bash
poetry run python main.py
```

## Описание модулей

1. **Маскировка карт и счетов (`src/masks.py`)** — функции `get_mask_card_number` и `get_mask_account` для скрытия номеров карт и банковских счетов с записью логов работы и ошибок в `logs/masks.log`.
2. **Форматирование данных (`src/widget.py`)** — функции `mask_account_card` и `get_date` для распознавания типа реквизитов и приведения дат к формату `ДД.ММ.ГГГГ`.
3. **Обработка операций (`src/processing.py`)** — функции `filter_by_state` и `sort_by_date` для фильтрации списков транзакций по статусу и сортировки по дате.
4. **Генераторы для работы с транзакциями (`src/generators.py`)** — функции-генераторы `filter_by_currency` (фильтрация операций по коду валюты), `transaction_descriptions` (поочередная выдача описаний операций) и `card_number_generator` (генерация номеров банковских карт в заданном диапазоне).
5. **Декораторы логирования (`src/decorators.py`)** — декоратор `log` для автоматической записи результатов выполнения функций или возникших ошибок с входными аргументами в файл или консоль.
6. **Работа с JSON-файлами (`src/utils.py`)** — функция `get_transactions_from_json` для чтения списка финансовых транзакций из JSON-файла с обработкой случаев отсутствующего, пустого или некорректного файла и записью логов в `logs/utils.log`.
7. **Конвертация валют через внешний API (`src/external_api.py`)** — функция `returns_transaction_amount`, которая возвращает сумму транзакции в рублях (`float`), обращаясь к внешнему API для конвертации операций в `USD` и `EUR`.

## Примеры использования

### Работа с JSON и конвертация валют
```python
from src.external_api import returns_transaction_amount
from src.utils import get_transactions_from_json

# 1. Загрузка списка транзакций из JSON-файла
transactions = get_transactions_from_json("data/operations.json")

# 2. Получение суммы транзакции в рублях (с автоматической конвертацией USD/EUR)
if transactions:
    amount_in_rub = returns_transaction_amount(transactions[0])
    print(amount_in_rub)
```

### Работа с генераторами
```python
from src.generators import card_number_generator, filter_by_currency, transaction_descriptions

# 1. Фильтрация транзакций по валюте
usd_transactions = filter_by_currency(transactions, "USD")
for _ in range(2):
    print(next(usd_transactions))

# 2. Получение описаний операций по очереди
descriptions = transaction_descriptions(transactions)
for _ in range(5):
    print(next(descriptions))

# 3. Генерация номеров карт в формате XXXX XXXX XXXX XXXX
for card_number in card_number_generator(1, 5):
    print(card_number)
```

### Логирование с помощью декоратора `log`
```python
from src.decorators import log

# Запись логов в файл
@log(filename="mylog.txt")
def my_function(x: int, y: int) -> int:
    return x + y

# Вывод логов в консоль (если filename не указан)
@log()
def divide(x: int, y: int) -> float:
    return x / y
```

## Тестирование

Для проверки корректности работы всех функций проекта написаны модульные тесты с использованием **pytest**, фикстур (`@pytest.fixture`, `capsys`, `tmp_path`), параметризации (`@pytest.mark.parametrize`), а также `Mock` и `patch` (`unittest.mock`) для изоляции файловых операций и сетевых запросов к API.

### Структура тестов
- `tests/conftest.py` — общие фикстуры с тестовыми наборами банковских операций.
- `tests/test_masks.py` — тесты для функций маскирования номеров карт и счетов (`src/masks.py`).
- `tests/test_widget.py` — тесты для функций обработки реквизитов и форматирования дат (`src/widget.py`).
- `tests/test_processing.py` — тесты для фильтрации и сортировки операций (`src/processing.py`).
- `tests/test_generators.py` — тесты для функций-генераторов (`src/generators.py`).
- `tests/test_decorators.py` — тесты для декоратора логирования (`src/decorators.py`).
- `tests/test_utils.py` — тесты для чтения транзакций из JSON-файла с использованием `mock_open` и `patch` (`src/utils.py`).
- `tests/test_external_api.py` — тесты для конвертации валют с использованием `patch` (`src/external_api.py`).

### Запуск тестов и проверка покрытия
Для запуска всех тестов выполните команду:
```bash
poetry run pytest
```

Для запуска тестов с подсчетом покрытия кода и генерацией HTML-отчета выполните:
```bash
poetry run pytest --cov=src --cov-report=html
```
Текущее покрытие функционального кода (`src/`) тестами составляет **100%** (при минимальном требовании 80%). Актуальный HTML-отчет сохранен в директории `htmlcov/index.html`.

## Что выполнено
- [x] Настроен проект и окружение через Poetry
- [x] Написаны функции маскирования карт и счетов (`src/masks.py`)
- [x] Добавлен модуль обработки данных карт, счетов и дат (`src/widget.py`)
- [x] Реализованы функции фильтрации по статусу и сортировки по дате (`src/processing.py`)
- [x] Реализован модуль генераторов для обработки транзакций и генерации номеров карт (`src/generators.py`)
- [x] Реализован декоратор `log` для логирования выполнения функций и ошибок (`src/decorators.py`)
- [x] Реализован модуль чтения транзакций из JSON-файла (`src/utils.py`)
- [x] Реализован модуль конвертации валют через внешний API (`src/external_api.py`)
- [x] Настроено логирование работы и ошибок модулей `utils` и `masks` в директорию `logs/`
- [x] Настроена работа с переменными окружения через `.env` и `.env.example`
- [x] Написаны юнит-тесты с использованием фикстур, параметризации, `Mock` и `patch` (`tests/`)
- [x] Сгенерирован HTML-отчет о покрытии кода тестами (`htmlcov/`)

## Автор

- [Alex Bakal (ddubokk)](https://github.com/ddubokk)
