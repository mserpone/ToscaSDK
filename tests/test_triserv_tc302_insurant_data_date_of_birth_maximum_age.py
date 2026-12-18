"""TC-302 Insurant Data - Date of Birth maximum age

qTest: project 251591 (Tricentis One Testing), TC-302, folder 14418245 (Triserv).

Scenario: Insurant must not be older than 70.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.

KNOWN DIFFERENCE between the manual test and the app (the test ends as an expected failure after checking all other values):
  - the app rejects a birth date exactly 70 years ago (the insurant has to be younger than 70)
"""
from triserv_common import (
    check_values,
    fmt,
    goto_insurant,
    open_vehicle_form,
    report_known,
    years_ago,
)


def test_insurant_data_date_of_birth_maximum_age(tb):
    """TC-302 Insurant Data - Date of Birth maximum age

    Insurant must not be older than 70.
    """
    known = []
    with tb.group("Open the app, click Automobile, complete Enter Vehicle Data and click Next"):
        page = open_vehicle_form(tb, "automobile")
        goto_insurant(page, "automobile")
    with tb.group("Enter 'date exactly 70 years ago' in Date of Birth and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "birthdate", [(fmt(years_ago(70)), True, 'the app rejects a birth date exactly 70 years ago (the insurant has to be younger than 70)')])
    with tb.group("Enter 'date 71 years ago' in Date of Birth and move focus to the next field: Validation error is shown"):
        known += check_values(page, "birthdate", [(fmt(years_ago(71)), False)])
    report_known(known)
