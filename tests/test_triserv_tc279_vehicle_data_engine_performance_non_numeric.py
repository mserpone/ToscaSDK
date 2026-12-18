"""TC-279 Vehicle Data - Engine Performance non-numeric

qTest: project 251591 (Tricentis One Testing), TC-279, folder 14418245 (Triserv).

Scenario: Reject non-numeric Engine Performance values.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.

KNOWN DIFFERENCE between the manual test and the app (the test ends as an expected failure after checking all other values):
  - the app accepts a decimal value such as 12.5 for Engine Performance (it only checks the range 1 to 2000)
"""
from triserv_common import (
    check_values,
    open_vehicle_form,
    report_known,
)


def test_vehicle_data_engine_performance_non_numeric(tb):
    """TC-279 Vehicle Data - Engine Performance non-numeric

    Reject non-numeric Engine Performance values.
    """
    known = []
    with tb.group("Open the app and click Automobile"):
        page = open_vehicle_form(tb, "automobile")
    with tb.group("Enter 'abc' in Engine Performance and move focus to the next field: Validation error is shown"):
        known += check_values(page, "engineperformance", [("abc", False)])
    with tb.group("Enter '12.5' in Engine Performance and move focus to the next field: Validation error is shown"):
        known += check_values(page, "engineperformance", [("12.5", False, 'the app accepts a decimal value such as 12.5 for Engine Performance (it only checks the range 1 to 2000)')])
    with tb.group("Enter '-10' in Engine Performance and move focus to the next field: Validation error is shown"):
        known += check_values(page, "engineperformance", [("-10", False)])
    report_known(known)
