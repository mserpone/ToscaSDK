"""TC-298 Insurant Data - Date of Birth minimum age

qTest: project 251591 (Tricentis One Testing), TC-298, folder 14418245 (Triserv).

Scenario: Insurant must be at least 18.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.
"""
from datetime import timedelta

from triserv_common import (
    check_values,
    fmt,
    goto_insurant,
    open_vehicle_form,
    report_known,
    years_ago,
)


def test_insurant_data_date_of_birth_minimum_age(tb):
    """TC-298 Insurant Data - Date of Birth minimum age

    Insurant must be at least 18.
    """
    known = []
    with tb.group("Open the app, click Automobile, complete Enter Vehicle Data and click Next"):
        page = open_vehicle_form(tb, "automobile")
        goto_insurant(page, "automobile")
    with tb.group("Enter 'date exactly 18 years ago' in Date of Birth and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "birthdate", [(fmt(years_ago(18)), True)])
    with tb.group("Enter 'date 18 years ago + 1 day' in Date of Birth and move focus to the next field: Validation error is shown"):
        known += check_values(page, "birthdate", [(fmt(years_ago(18) + timedelta(days=1)), False)])
    report_known(known)
