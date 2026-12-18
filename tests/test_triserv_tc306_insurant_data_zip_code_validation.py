"""TC-306 Insurant Data - Zip Code validation

qTest: project 251591 (Tricentis One Testing), TC-306, folder 14418245 (Triserv).

Scenario: Zip Code must be numeric and within allowed length.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.
"""
from triserv_common import (
    check_values,
    goto_insurant,
    open_vehicle_form,
    report_known,
)


def test_insurant_data_zip_code_validation(tb):
    """TC-306 Insurant Data - Zip Code validation

    Zip Code must be numeric and within allowed length.
    """
    known = []
    with tb.group("Open the app, click Automobile, complete Enter Vehicle Data and click Next"):
        page = open_vehicle_form(tb, "automobile")
        goto_insurant(page, "automobile")
    with tb.group("Enter '123' in Zip Code and move focus to the next field: Validation error is shown"):
        known += check_values(page, "zipcode", [("123", False)])
    with tb.group("Enter '1234' in Zip Code and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "zipcode", [("1234", True)])
    with tb.group("Enter '12345678' in Zip Code and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "zipcode", [("12345678", True)])
    with tb.group("Enter '123456789' in Zip Code and move focus to the next field: Validation error is shown"):
        known += check_values(page, "zipcode", [("123456789", False)])
    with tb.group("Enter '84A21' in Zip Code and move focus to the next field: Validation error is shown"):
        known += check_values(page, "zipcode", [("84A21", False)])
    report_known(known)
