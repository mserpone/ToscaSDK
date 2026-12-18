"""TC-285 Vehicle Data - Date of Manufacture in future

qTest: project 251591 (Tricentis One Testing), TC-285, folder 14418245 (Triserv).

Scenario: Date of Manufacture must be in the past.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.
"""
from triserv_common import (
    check_values,
    days_ahead,
    fmt,
    open_vehicle_form,
    report_known,
)


def test_vehicle_data_date_of_manufacture_in_future(tb):
    """TC-285 Vehicle Data - Date of Manufacture in future

    Date of Manufacture must be in the past.
    """
    known = []
    with tb.group("Open the app and click Automobile"):
        page = open_vehicle_form(tb, "automobile")
    with tb.group("Enter 'tomorrow's date' in Date of Manufacture and move focus to the next field: Validation error is shown"):
        known += check_values(page, "dateofmanufacture", [(fmt(days_ahead(1)), False)])
    report_known(known)
