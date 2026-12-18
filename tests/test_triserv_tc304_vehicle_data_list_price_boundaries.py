"""TC-304 Vehicle Data - List Price boundaries

qTest: project 251591 (Tricentis One Testing), TC-304, folder 14418245 (Triserv).

Scenario: Check List Price ($) limits.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.
"""
from triserv_common import (
    check_values,
    open_vehicle_form,
    report_known,
)


def test_vehicle_data_list_price_boundaries(tb):
    """TC-304 Vehicle Data - List Price boundaries

    Check List Price ($) limits.
    """
    known = []
    with tb.group("Open the app and click Automobile"):
        page = open_vehicle_form(tb, "automobile")
    with tb.group("Enter '500' in List Price and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "listprice", [("500", True)])
    with tb.group("Enter '499' in List Price and move focus to the next field: Validation error is shown"):
        known += check_values(page, "listprice", [("499", False)])
    with tb.group("Enter '100000' in List Price and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "listprice", [("100000", True)])
    with tb.group("Enter '100001' in List Price and move focus to the next field: Validation error is shown"):
        known += check_values(page, "listprice", [("100001", False)])
    report_known(known)
