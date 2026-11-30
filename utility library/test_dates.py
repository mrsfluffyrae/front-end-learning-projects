from datetime import date

import pytest

from utilkit import add_business_days, days_between, is_weekend, parse_date


def test_parse_date():
    assert parse_date("2026-11-30") == date(2026, 11, 30)


def test_parse_date_invalid():
    with pytest.raises(ValueError):
        parse_date("30/11/2026")


def test_days_between_is_symmetric():
    first, second = date(2026, 1, 1), date(2026, 1, 31)
    assert days_between(first, second) == 30
    assert days_between(second, first) == 30


def test_is_weekend():
    assert is_weekend(date(2026, 11, 28))
    assert not is_weekend(date(2026, 11, 30))


def test_add_business_days_skips_weekend():
    assert add_business_days(date(2026, 11, 27), 1) == date(2026, 11, 30)


def test_add_business_days_zero():
    assert add_business_days(date(2026, 11, 28), 0) == date(2026, 11, 28)


def test_add_business_days_negative():
    with pytest.raises(ValueError):
        add_business_days(date(2026, 11, 30), -1)
