"""TC-311 Navigation - Tab counter tracks missing fields

qTest: project 251591 (Tricentis One Testing), TC-311, folder 14418245 (Triserv).

Scenario: Tab counter decrements as required fields are filled.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
"""
from triserv_common import VEHICLES, counter, open_vehicle_form, set_value, tab_is_green


def test_navigation_tab_counter_tracks_missing_fields(tb):
    """TC-311 Navigation - Tab counter tracks missing fields

    Tab counter decrements as required fields are filled.
    """
    with tb.group("Open the app and click Automobile: the Vehicle Data counter shows the number of required fields"):
        page = open_vehicle_form(tb, "automobile")
        fields = VEHICLES["automobile"]
        required = len(fields) - 1  # License Plate Number is optional
        assert counter(page, "entervehicledata") == required
        assert not tab_is_green(page, "entervehicledata")
    with tb.group("Fill one required field: the counter decreases by 1"):
        field_id, kind, value = fields[0]
        set_value(page, field_id, kind, value)
        assert counter(page, "entervehicledata") == required - 1
    with tb.group("Fill the remaining required fields: the counter shows 0 and the tab indicator turns green"):
        for field_id, kind, value in fields[1:]:
            set_value(page, field_id, kind, value)
        assert counter(page, "entervehicledata") == 0
        assert tab_is_green(page, "entervehicledata")
