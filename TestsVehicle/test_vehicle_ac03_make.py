"""AC3 - Vehicle Make validation: Make must be selected from the dropdown before proceeding."""
import pytest

from vehicle_form import fill, next_advances, next_blocked, open_vehicle_page


def test_no_make_blocks_next(tb):
    page = open_vehicle_page(tb)
    fill(page, make=None)
    next_blocked(tb, page)


@pytest.mark.parametrize("make", ["Audi", "BMW", "Ford", "Honda", "Mercedes Benz", "Toyota"])
def test_selected_make_allows_next(tb, make):
    page = open_vehicle_page(tb)
    fill(page, make=make)
    next_advances(page)
