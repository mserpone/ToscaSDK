"""TC-309 Vehicle Data - Annual Mileage boundaries

qTest: project 251591 (Tricentis One Testing), TC-309, folder 14418245 (Triserv).

Scenario: Check Annual Mileage (mi) limits.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.
"""
from triserv_common import (
    check_values,
    open_vehicle_form,
    report_known,
)


def test_vehicle_data_annual_mileage_boundaries(tb):
    """TC-309 Vehicle Data - Annual Mileage boundaries

    Check Annual Mileage (mi) limits.
    """
    known = []
    with tb.group("Open the app and click Automobile"):
        page = open_vehicle_form(tb, "automobile")
    with tb.group("Enter '100' in Annual Mileage and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "annualmileage", [("100", True)])
    with tb.group("Enter '99' in Annual Mileage and move focus to the next field: Validation error is shown"):
        known += check_values(page, "annualmileage", [("99", False)])
    with tb.group("Enter '100000' in Annual Mileage and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "annualmileage", [("100000", True)])
    with tb.group("Enter '100001' in Annual Mileage and move focus to the next field: Validation error is shown"):
        known += check_values(page, "annualmileage", [("100001", False)])
    report_known(known)
