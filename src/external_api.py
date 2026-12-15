import os
from typing import Any

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY: str = os.getenv("API_KEY", "")
BASE_URL: str = "https://api.apilayer.com/exchangerates_data/convert"


def returns_transaction_amount(transaction: dict[str, Any]) -> float:
    """
    Функция принимает на вход транзакцию и возвращает сумму транзакции (amount) в рублях,
    тип данных - float. Если транзакция была в USD или EUR, происходит обращение к внешнему API
    для получения текущего курса валют и конвертации суммы операции в рубли.
    """
    amount: float = float(transaction["operationAmount"]["amount"])
    currency: str = transaction["operationAmount"]["currency"]["code"]

    if currency == "RUB":
        return round(amount, 2)

    elif currency in ["USD", "EUR"]:
        params: dict[str, str] = {"to": "RUB", "from": currency, "amount": str(amount)}
        headers: dict[str, str] = {"apikey": API_KEY}
        response = requests.get(BASE_URL, headers=headers, params=params, timeout=10)

        if response.status_code == 200:
            data = response.json()
            converted_amount = float(data.get("result", 0))
            return round(converted_amount, 2)
        else:
            raise Exception(f"Ошибка получения данных о курсе валют: {response.status_code}")

    else:
        raise ValueError("Неизвестная валюта")
