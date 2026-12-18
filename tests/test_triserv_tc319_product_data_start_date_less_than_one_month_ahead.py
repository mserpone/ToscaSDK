"""TC-319 Product Data - Start Date less than one month ahead

qTest: project 251591 (Tricentis One Testing), TC-319, folder 14418245 (Triserv).

Scenario: Start Date must be at least one month in the future.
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


def test_product_data_start_date_less_than_one_month_ahead(tb):
    """TC-319 Product Data - Start Date less than one month ahead

    Start Date must be at least one month in the future.
    """
    known = []
    with tb.group("Open the app, click Automobile, complete Vehicle and Insurant Data and click Next to Enter Product Data"):
        page = open_vehicle_form(tb, "automobile")
        goto_product(page, "automobile")
    with tb.group("Enter 'today' in Start Date and move focus to the next field: Validation error is shown"):
        known += check_values(page, "startdate", [(fmt(days_ahead(0)), False)])
    with tb.group("Enter 'today + 29 days' in Start Date and move focus to the next field: Validation error is shown"):
        known += check_values(page, "startdate", [(fmt(days_ahead(29)), False)])
    report_known(known)
