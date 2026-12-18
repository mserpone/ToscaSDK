"""TC-291 Vehicle Data - Date of Manufacture invalid format

qTest: project 251591 (Tricentis One Testing), TC-291, folder 14418245 (Triserv).

Scenario: Date must use MM/DD/YYYY.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.
"""
from triserv_common import (
    check_values,
    open_vehicle_form,
    report_known,
)


def test_vehicle_data_date_of_manufacture_invalid_format(tb):
    """TC-291 Vehicle Data - Date of Manufacture invalid format

    Date must use MM/DD/YYYY.
    """
    known = []
    with tb.group("Open the app and click Automobile"):
        page = open_vehicle_form(tb, "automobile")
    with tb.group("Enter '2020-06-15' in Date of Manufacture and move focus to the next field: Validation error is shown"):
        known += check_values(page, "dateofmanufacture", [("2020-06-15", False)])
    with tb.group("Enter '31/12/2020' in Date of Manufacture and move focus to the next field: Validation error is shown"):
        known += check_values(page, "dateofmanufacture", [("31/12/2020", False)])
    with tb.group("Enter '06/15/2020' in Date of Manufacture and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "dateofmanufacture", [("06/15/2020", True)])
    report_known(known)
