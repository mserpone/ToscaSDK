"""AC10 - Next button behavior: navigation proceeds only when all mandatory fields are valid."""
import pytest

from vehicle_form import fill, next_advances, next_blocked, open_vehicle_page

MANDATORY = ["make", "engine", "dom", "seats", "fuel", "price", "mileage"]


def test_all_valid_allows_next(tb):
    page = open_vehicle_page(tb)
    fill(page)
    next_advances(page)


def test_empty_form_blocks_next(tb):
    page = open_vehicle_page(tb)
    next_blocked(tb, page)


@pytest.mark.parametrize("missing", MANDATORY)
def test_one_missing_mandatory_field_blocks_next(tb, missing):
    page = open_vehicle_page(tb)
    fill(page, **{missing: None})
    next_blocked(tb, page)


def test_one_invalid_field_among_valid_ones_blocks_next(tb):
    page = open_vehicle_page(tb)
    fill(page, engine="abc")
    next_blocked(tb, page)


def test_blocked_then_corrected_allows_next(tb):
    """After a blocked attempt, fixing the field lets the user continue."""
    page = open_vehicle_page(tb)
    fill(page, engine=None)
    next_blocked(tb, page)
    page.textbox(id="engineperformance").input("100")
    next_advances(page)
