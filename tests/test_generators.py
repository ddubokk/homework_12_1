from typing import Any

import pytest

from src.generators import card_number_generator, filter_by_currency, transaction_descriptions


@pytest.fixture
def sample_transactions() -> list[dict[str, Any]]:
    """Фикстура со списком тестовых банковских транзакций."""
    return [
        {
            "id": 939719570,
            "state": "EXECUTED",
            "date": "2018-06-30T02:08:58.425572",
            "operationAmount": {
                "amount": "9824.07",
                "currency": {"name": "USD", "code": "USD"},
            },
            "description": "Перевод организации",
            "from": "Счет 75106830613657916952",
            "to": "Счет 11776614605963066702",
        },
        {
            "id": 142264268,
            "state": "EXECUTED",
            "date": "2019-04-04T23:20:05.206878",
            "operationAmount": {
                "amount": "79114.93",
                "currency": {"name": "USD", "code": "USD"},
            },
            "description": "Перевод со счета на счет",
            "from": "Счет 19708645243227258542",
            "to": "Счет 75651667383060284188",
        },
        {
            "id": 873106923,
            "state": "EXECUTED",
            "date": "2019-03-23T01:09:46.296404",
            "operationAmount": {
                "amount": "43318.34",
                "currency": {"name": "руб.", "code": "RUB"},
            },
            "description": "Перевод с карты на карту",
            "from": "Счет 44812258784861134719",
            "to": "Счет 74489636417521191160",
        },
    ]


@pytest.mark.parametrize(
    "currency, expected_ids",
    [
        ("USD", [939719570, 142264268]),
        ("RUB", [873106923]),
        ("EUR", []),
    ],
)
def test_filter_by_currency(sample_transactions: list[dict[str, Any]], currency: str, expected_ids: list[int]) -> None:
    """Проверяет фильтрацию транзакций по коду валюты."""
    result = list(filter_by_currency(sample_transactions, currency))
    assert [item["id"] for item in result] == expected_ids


def test_filter_by_currency_empty_list() -> None:
    """Проверяет работу filter_by_currency при передаче пустого списка."""
    assert list(filter_by_currency([], "USD")) == []


def test_transaction_descriptions(sample_transactions: list[dict[str, Any]]) -> None:
    """Проверяет поочередную выдачу описаний транзакций."""
    descriptions = transaction_descriptions(sample_transactions)
    assert next(descriptions) == "Перевод организации"
    assert next(descriptions) == "Перевод со счета на счет"
    assert next(descriptions) == "Перевод с карты на карту"


def test_transaction_descriptions_empty_list() -> None:
    """Проверяет работу transaction_descriptions с пустым списком."""
    assert list(transaction_descriptions([])) == []


@pytest.mark.parametrize(
    "start, stop, expected",
    [
        (1, 3, ["0000 0000 0000 0001", "0000 0000 0000 0002", "0000 0000 0000 0003"]),
        (9999999999999998, 9999999999999999, ["9999 9999 9999 9998", "9999 9999 9999 9999"]),
        (7, 7, ["0000 0000 0000 0007"]),
    ],
)
def test_card_number_generator(start: int, stop: int, expected: list[str]) -> None:
    """Проверяет генерацию номеров карт в заданном диапазоне и формате."""
    assert list(card_number_generator(start, stop)) == expected
