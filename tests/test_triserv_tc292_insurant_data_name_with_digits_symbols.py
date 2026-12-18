"""TC-292 Insurant Data - Name with digits/symbols

qTest: project 251591 (Tricentis One Testing), TC-292, folder 14418245 (Triserv).

Scenario: First and Last Name reject digits and symbols.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.
"""
from triserv_common import (
    check_values,
    goto_insurant,
    open_vehicle_form,
    report_known,
)


def test_insurant_data_name_with_digits_symbols(tb):
    """TC-292 Insurant Data - Name with digits/symbols

    First and Last Name reject digits and symbols.
    """
    known = []
    with tb.group("Open the app, click Automobile, complete Enter Vehicle Data and click Next"):
        page = open_vehicle_form(tb, "automobile")
        goto_insurant(page, "automobile")
    with tb.group("Enter 'John3' in First Name and move focus to the next field: Validation error is shown"):
        known += check_values(page, "firstname", [("John3", False)])
    with tb.group("Enter 'J@hn' in First Name and move focus to the next field: Validation error is shown"):
        known += check_values(page, "firstname", [("J@hn", False)])
    with tb.group("Enter 'John' in First Name and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "firstname", [("John", True)])
    report_known(known)
