import logging

logger = logging.getLogger("masks")
logger.setLevel(logging.DEBUG)

file_handler = logging.FileHandler("logs/masks.log", mode="w", encoding="utf-8")
file_formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
file_handler.setFormatter(file_formatter)
logger.addHandler(file_handler)


def get_mask_card_number(card_number: str) -> str:
    """Принимает на вход номер карты и возвращает ее маску в формате XXXX XX** **** XXXX."""
    clean_number = card_number.replace(" ", "")

    if not clean_number.isdigit() or len(clean_number) != 16:
        logger.error("Передан некорректный номер карты")
        raise ValueError("Номер карты должен состоять строго из 16 цифр")

    masked_card = f"{clean_number[:4]} {clean_number[4:6]}** **** {clean_number[-4:]}"
    logger.info(f"Номер карты успешно замаскирован: {masked_card}")
    return masked_card


def get_mask_account(account_number: str) -> str:
    """Принимает на вход номер счета и возвращает ее маску в формате **XXXX."""
    clean_account = account_number.replace(" ", "")

    if not clean_account.isdigit() or len(clean_account) < 4:
        logger.error("Передан некорректный номер счета")
        raise ValueError("Номер счета должен состоять из цифр и содержать не менее 4 символов")

    masked_account = f"**{clean_account[-4:]}"
    logger.info(f"Номер счета успешно замаскирован: {masked_account}")
    return masked_account
