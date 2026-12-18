"""TC-281 Product Data - Start Date valid

qTest: project 251591 (Tricentis One Testing), TC-281, folder 14418245 (Triserv).

Scenario: A start date two months ahead is accepted.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.
"""
from triserv_common import (
    check_values,
    days_ahead,
    fmt,
    goto_product,
    open_vehicle_form,
    report_known,
)


def test_product_data_start_date_valid(tb):
    """TC-281 Product Data - Start Date valid

    A start date two months ahead is accepted.
    """
    known = []
    with tb.group("Open the app, click Automobile, complete Vehicle and Insurant Data and click Next to Enter Product Data"):
        page = open_vehicle_form(tb, "automobile")
        goto_product(page, "automobile")
    with tb.group("Enter 'today + 2 months' in Start Date and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "startdate", [(fmt(days_ahead(60)), True)])
    report_known(known)
