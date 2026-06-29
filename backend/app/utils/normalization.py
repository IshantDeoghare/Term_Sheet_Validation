import re
from datetime import datetime

CURRENCY_MAP = {
    '$': 'USD',
    'usd': 'USD',
    'us dollar': 'USD',
    'eur': 'EUR',
    'euro': 'EUR',
}

DATE_FORMATS = [
    '%Y-%m-%d',
    '%d-%m-%Y',
    '%d/%m/%Y',
    '%d %b %Y',
    '%d %B %Y',
    '%b %d, %Y',
    '%B %d, %Y',
]


def normalize_currency(value: str | None) -> str | None:
    if not value:
        return None
    text = value.strip().lower()
    if text in CURRENCY_MAP:
        return CURRENCY_MAP[text]
    for symbol, code in CURRENCY_MAP.items():
        if symbol in text:
            return code
    return value.upper()


def normalize_date(value: str | None) -> str | None:
    if not value:
        return None
    text = value.strip()
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text, fmt).strftime('%Y-%m-%d')
        except ValueError:
            continue
    return text


def normalize_number(value: str | None) -> float | None:
    if not value:
        return None
    cleaned = re.sub(r'[,$%\s]', '', value)
    try:
        return float(cleaned)
    except ValueError:
        return None
