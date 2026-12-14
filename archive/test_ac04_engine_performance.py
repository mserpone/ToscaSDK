"""AC4 - Engine Performance validation: numeric only and mandatory."""
import pytest

from vehicle_page import fill, next_advances, next_blocked, open_vehicle_page


@pytest.mark.parametrize("value", [None, "abc", "12ab", "10 0", "!@#"],
                         ids=["empty", "letters", "mixed", "space", "symbols"])
def test_invalid_engine_performance_blocks_next(tb, value):
    page = open_vehicle_page(tb)
    fill(page, engine=value)
    next_blocked(tb, page)


def test_numeric_engine_performance_allows_next(tb):
    page = open_vehicle_page(tb)
    fill(page, engine="100")
    next_advances(page)
