"""TC-320 Vehicle Data - Engine Performance lower boundary

qTest: project 251591 (Tricentis One Testing), TC-320, folder 14418245 (Triserv).

Scenario: Check minimum allowed value for Engine Performance (kW).
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.
"""
from triserv_common import (
    check_values,
    open_vehicle_form,
    report_known,
)


def test_vehicle_data_engine_performance_lower_boundary(tb):
    """TC-320 Vehicle Data - Engine Performance lower boundary

    Check minimum allowed value for Engine Performance (kW).
    """
    known = []
    with tb.group("Open the app and click Automobile"):
        page = open_vehicle_form(tb, "automobile")
    with tb.group("Enter '1' in Engine Performance and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "engineperformance", [("1", True)])
    with tb.group("Enter '0' in Engine Performance and move focus to the next field: Validation error is shown"):
        known += check_values(page, "engineperformance", [("0", False)])
    report_known(known)
