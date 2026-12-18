"""TC-310 Insurant Data - Hobbies multi-select

qTest: project 251591 (Tricentis One Testing), TC-310, folder 14418245 (Triserv).

Scenario: Several hobbies can be selected and deselected.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
"""
from triserv_common import click_label, goto_insurant, is_checked, open_vehicle_form


def test_insurant_data_hobbies_multi_select(tb):
    """TC-310 Insurant Data - Hobbies multi-select

    Several hobbies can be selected and deselected.
    """
    with tb.group("Complete Enter Vehicle Data with valid values and click Next"):
        page = open_vehicle_form(tb, "automobile")
        goto_insurant(page)
    with tb.group("Check Speeding and Skydiving: both checkboxes are checked"):
        click_label(page, "speeding")
        click_label(page, "skydiving")
        assert is_checked(page, "speeding") and is_checked(page, "skydiving")
    with tb.group("Uncheck Speeding: only Skydiving remains checked"):
        click_label(page, "speeding")
        assert not is_checked(page, "speeding")
        assert is_checked(page, "skydiving")
        assert not any(is_checked(page, h) for h in ["bungeejumping", "cliffdiving", "other"])
