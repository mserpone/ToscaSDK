"""TC-308 Navigation - Next/Prev retains data

qTest: project 251591 (Tricentis One Testing), TC-308, folder 14418245 (Triserv).

Scenario: Data entered on a tab is kept when moving forward and back.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
"""
from triserv_common import (
    VEHICLES, active_tab, fill_vehicle, next_to, open_vehicle_form, selected_text,
)


def test_navigation_next_prev_retains_data(tb):
    """TC-308 Navigation - Next/Prev retains data

    Data entered on a tab is kept when moving forward and back.
    """
    with tb.group("Fill Enter Vehicle Data with valid values"):
        page = open_vehicle_form(tb, "automobile")
        fill_vehicle(page)
    with tb.group("Click Next: Enter Insurant Data is displayed"):
        next_to(page, "nextenterinsurantdata", "firstname")
        assert active_tab(page) == "Enter Insurant Data"
    with tb.group("Click Prev: Enter Vehicle Data is displayed"):
        page.button(id="preventervehicledata").click()
        page.element(id="make").verify(True, prop="Visible", timeout=30000)
        assert active_tab(page) == "Enter Vehicle Data"
    with tb.group("Review all vehicle fields: all previously entered values are still populated"):
        for field_id, kind, value in VEHICLES["automobile"]:
            if kind == "select":
                assert selected_text(page, field_id) == value, field_id
            else:
                assert page.javascript(f"return document.getElementById('{field_id}').value") == value, field_id
