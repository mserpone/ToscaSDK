"""AC5 - Date of Manufacture validation: valid, correctly formatted, not in the future."""
from datetime import date, timedelta

import pytest

from vehicle_page import fill, fmt, next_advances, next_blocked, open_vehicle_page

TOMORROW = fmt(date.today() + timedelta(days=1))
NEXT_YEAR = fmt(date.today() + timedelta(days=365))


@pytest.mark.parametrize(
    "value",
    [None, "13/45/2000", "02/30/2000", "2000-01-01", "01-01-2000", "abc", TOMORROW, NEXT_YEAR],
    ids=["empty", "bad-month-day", "no-such-day", "iso-format", "dash-format", "letters",
         "tomorrow", "next-year"],
)
def test_invalid_date_blocks_next(tb, value):
    page = open_vehicle_page(tb)
    fill(page, dom=value)
    next_blocked(tb, page)


@pytest.mark.parametrize("value", ["01/01/2000", fmt(date.today())], ids=["past", "today"])
def test_valid_date_allows_next(tb, value):
    page = open_vehicle_page(tb)
    fill(page, dom=value)
    next_advances(page)
