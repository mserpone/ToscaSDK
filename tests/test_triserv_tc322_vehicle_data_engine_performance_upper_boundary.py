"""TC-322 Vehicle Data - Engine Performance upper boundary

qTest: project 251591 (Tricentis One Testing), TC-322, folder 14418245 (Triserv).

Scenario: Check maximum allowed value for Engine Performance (kW).
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.
"""
from triserv_common import (
    check_values,
    open_vehicle_form,
    report_known,
)


def test_vehicle_data_engine_performance_upper_boundary(tb):
    """TC-322 Vehicle Data - Engine Performance upper boundary

    Check maximum allowed value for Engine Performance (kW).
    """
    known = []
    with tb.group("Open the app and click Automobile"):
        page = open_vehicle_form(tb, "automobile")
    with tb.group("Enter '2000' in Engine Performance and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "engineperformance", [("2000", True)])
    with tb.group("Enter '2001' in Engine Performance and move focus to the next field: Validation error is shown"):
        known += check_values(page, "engineperformance", [("2001", False)])
    report_known(known)
