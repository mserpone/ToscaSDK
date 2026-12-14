"""AC7 - List Price validation: only numeric values greater than zero are accepted.

The boundary case "1" follows the requirement (greater than zero). The sample app may
enforce its own, higher minimum; a failure there is a requirement/app mismatch to report,
not a test to loosen.
"""
import pytest

from vehicle_form import fill, next_advances, next_blocked, open_vehicle_page


@pytest.mark.parametrize("value", [None, "abc", "0", "-100", "10k", "1.5.2"],
                         ids=["empty", "letters", "zero", "negative", "suffix", "two-dots"])
def test_invalid_list_price_blocks_next(tb, value):
    page = open_vehicle_page(tb)
    fill(page, price=value)
    next_blocked(tb, page)


@pytest.mark.parametrize("value", ["10000", "1"], ids=["typical", "boundary-one"])
def test_valid_list_price_allows_next(tb, value):
    page = open_vehicle_page(tb)
    fill(page, price=value)
    next_advances(page)
