from unittest.mock import patch

import pytest

from src.external_api import returns_transaction_amount

data_rub = {
    "id": 441945886,
    "state": "EXECUTED",
    "date": "2019-08-26T10:50:58.294041",
    "operationAmount": {"amount": "31957.58", "currency": {"name": "руб.", "code": "RUB"}},
}

data_usd = {
    "id": 41428829,
    "state": "EXECUTED",
    "date": "2019-07-03T18:35:29.512364",
    "operationAmount": {"amount": "8221.37", "currency": {"name": "USD", "code": "USD"}},
}

data_eur = {
    "id": 939719570,
    "state": "EXECUTED",
    "date": "2018-06-30T02:08:58.425572",
    "operationAmount": {"amount": "9824.07", "currency": {"name": "EUR", "code": "EUR"}},
}

data_unknown = {
    "id": 123456789,
    "state": "EXECUTED",
    "date": "2020-01-01T00:00:00.000000",
    "operationAmount": {"amount": "100.00", "currency": {"name": "GBP", "code": "GBP"}},
}


def test_returns_transaction_amount_rub() -> None:
    """Тестирует возврат суммы без обращения к API, если валюта транзакции — RUB."""
    assert returns_transaction_amount(data_rub) == 31957.58


@patch("src.external_api.requests.get")
def test_returns_transaction_amount_usd(mock_request_get) -> None:
    """Тестирует конвертацию суммы транзакции из USD в рубли при успешном ответе API (код 200)."""
    mock_request_get.return_value.status_code = 200
    mock_request_get.return_value.json.return_value = {"result": "3000.00"}

    assert returns_transaction_amount(data_usd) == 3000.00


@patch("src.external_api.requests.get")
def test_returns_transaction_amount_eur(mock_request_get) -> None:
    """Тестирует конвертацию суммы транзакции из EUR в рубли при успешном ответе API (код 200)."""
    mock_request_get.return_value.status_code = 200
    mock_request_get.return_value.json.return_value = {"result": "9500.55"}

    assert returns_transaction_amount(data_eur) == 9500.55


@patch("src.external_api.requests.get")
def test_returns_transaction_amount_usd_error(mock_request_get) -> None:
    """Тестирует выброс исключения при ошибке запроса к внешнему API (код ответа != 200)."""
    mock_request_get.return_value.status_code = 404
    mock_request_get.return_value.json.return_value = {"result": "3000.00"}

    with pytest.raises(Exception, match="Ошибка получения данных о курсе валют: 404"):
        returns_transaction_amount(data_usd)


def test_returns_transaction_amount_unknown_currency() -> None:
    """Тестирует выброс ValueError при передаче транзакции с неподдерживаемой валютой."""
    with pytest.raises(ValueError, match="Неизвестная валюта"):
        returns_transaction_amount(data_unknown)
