"""TC-283 Send Quote - Weak password

qTest: project 251591 (Tricentis One Testing), TC-283, folder 14418245 (Triserv).

Scenario: Password must meet complexity rules.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.
"""
from triserv_common import (
    check_values,
    goto_send_quote,
    open_vehicle_form,
    report_known,
)


def test_send_quote_weak_password(tb):
    """TC-283 Send Quote - Weak password

    Password must meet complexity rules.
    """
    known = []
    with tb.group("Open the app, click Automobile, complete tabs 1-4 with valid values (select Silver) and click Next to Send Quote"):
        page = open_vehicle_form(tb, "automobile")
        goto_send_quote(page, "automobile")
    with tb.group("Enter 'abc' in Password and move focus to the next field: Validation error is shown"):
        known += check_values(page, "password", [("abc", False)])
    with tb.group("Enter 'password' in Password and move focus to the next field: Validation error is shown"):
        known += check_values(page, "password", [("password", False)])
    with tb.group("Enter '12345678' in Password and move focus to the next field: Validation error is shown"):
        known += check_values(page, "password", [("12345678", False)])
    with tb.group("Enter 'Test1234!' in Password and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "password", [("Test1234!", True)])
    report_known(known)
