"""AC6 - Dropdown validation: default selections are not accepted for mandatory dropdowns."""
import pytest

from vehicle_form import fill, next_advances, next_blocked, open_vehicle_page


@pytest.mark.parametrize("field", ["make", "seats", "fuel"])
def test_default_dropdown_blocks_next(tb, field):
    page = open_vehicle_page(tb)
    fill(page, **{field: None})
    next_blocked(tb, page)


def test_all_dropdowns_selected_allows_next(tb):
    page = open_vehicle_page(tb)
    fill(page, make="Ford", seats="2", fuel="Gas")
    next_advances(page)
