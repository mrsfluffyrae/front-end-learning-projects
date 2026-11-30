from datetime import date, datetime, timedelta


def parse_date(value: str, fmt: str = "%Y-%m-%d") -> date:
    return datetime.strptime(value, fmt).date()


def days_between(start: date, end: date) -> int:
    return abs((end - start).days)


def is_weekend(day: date) -> bool:
    return day.weekday() >= 5


def add_business_days(start: date, days: int) -> date:
    if days < 0:
        raise ValueError("days must not be negative")
    current = start
    remaining = days
    while remaining > 0:
        current += timedelta(days=1)
        if not is_weekend(current):
            remaining -= 1
    return current
