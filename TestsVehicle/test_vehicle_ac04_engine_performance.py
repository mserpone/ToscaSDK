"""AC4 - Engine Performance validation: only numeric values are accepted and the field is mandatory."""
import pytest

from vehicle_form import fill, next_advances, next_blocked, open_vehicle_page


@pytest.mark.parametrize("value", [None, "abc", "12ab", "10 0", "!@#", "1e5x"],
                         ids=["empty", "letters", "mixed", "space", "symbols", "exponent-text"])
def test_invalid_engine_performance_blocks_next(tb, value):
    page = open_vehicle_page(tb)
    fill(page, engine=value)
    next_blocked(tb, page)


def test_numeric_engine_performance_allows_next(tb):
    page = open_vehicle_page(tb)
    fill(page, engine="100")
    next_advances(page)
