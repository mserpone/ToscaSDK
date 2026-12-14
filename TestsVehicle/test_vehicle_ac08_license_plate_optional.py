"""AC8 - License Plate Number is optional and does not block navigation."""
import pytest

from vehicle_form import fill, next_advances, open_vehicle_page


@pytest.mark.parametrize("plate", [None, "ABC1234"], ids=["blank", "filled"])
def test_license_plate_does_not_block_next(tb, plate):
    page = open_vehicle_page(tb)
    fill(page, plate=plate)
    next_advances(page)
