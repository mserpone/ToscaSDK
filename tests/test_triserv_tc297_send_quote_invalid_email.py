"""TC-297 Send Quote - Invalid e-mail

qTest: project 251591 (Tricentis One Testing), TC-297, folder 14418245 (Triserv).

Scenario: E-Mail must be a valid address.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.
"""
from triserv_common import (
    check_values,
    goto_send_quote,
    open_vehicle_form,
    report_known,
)


def test_send_quote_invalid_email(tb):
    """TC-297 Send Quote - Invalid e-mail

    E-Mail must be a valid address.
    """
    known = []
    with tb.group("Open the app, click Automobile, complete tabs 1-4 with valid values (select Silver) and click Next to Send Quote"):
        page = open_vehicle_form(tb, "automobile")
        goto_send_quote(page, "automobile")
    with tb.group("Enter 'john@' in E-Mail and move focus to the next field: Validation error is shown"):
        known += check_values(page, "email", [("john@", False)])
    with tb.group("Enter 'john.doe.com' in E-Mail and move focus to the next field: Validation error is shown"):
        known += check_values(page, "email", [("john.doe.com", False)])
    with tb.group("Enter '@x.com' in E-Mail and move focus to the next field: Validation error is shown"):
        known += check_values(page, "email", [("@x.com", False)])
    report_known(known)
