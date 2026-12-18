"""TC-318 Vehicle Data - Truck Total Weight boundaries

qTest: project 251591 (Tricentis One Testing), TC-318, folder 14418245 (Triserv).

Scenario: Check Total Weight (kg) limits for Truck.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.
"""
from triserv_common import (
    check_values,
    open_vehicle_form,
    report_known,
)


def test_vehicle_data_truck_total_weight_boundaries(tb):
    """TC-318 Vehicle Data - Truck Total Weight boundaries

    Check Total Weight (kg) limits for Truck.
    """
    known = []
    with tb.group("Open the app and click Truck"):
        page = open_vehicle_form(tb, "truck")
    with tb.group("Enter '100' in Total Weight and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "totalweight", [("100", True)])
    with tb.group("Enter '99' in Total Weight and move focus to the next field: Validation error is shown"):
        known += check_values(page, "totalweight", [("99", False)])
    with tb.group("Enter '50000' in Total Weight and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "totalweight", [("50000", True)])
    with tb.group("Enter '50001' in Total Weight and move focus to the next field: Validation error is shown"):
        known += check_values(page, "totalweight", [("50001", False)])
    report_known(known)
