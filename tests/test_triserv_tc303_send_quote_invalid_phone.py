"""TC-303 Send Quote - Invalid phone

qTest: project 251591 (Tricentis One Testing), TC-303, folder 14418245 (Triserv).

Scenario: Phone must be numeric with valid length.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.
"""
from triserv_common import (
    check_values,
    goto_send_quote,
    open_vehicle_form,
    report_known,
)


def test_send_quote_invalid_phone(tb):
    """TC-303 Send Quote - Invalid phone

    Phone must be numeric with valid length.
    """
    known = []
    with tb.group("Open the app, click Automobile, complete tabs 1-4 with valid values (select Silver) and click Next to Send Quote"):
        page = open_vehicle_form(tb, "automobile")
        goto_send_quote(page, "automobile")
    with tb.group("Enter 'abc123' in Phone and move focus to the next field: Validation error is shown"):
        known += check_values(page, "phone", [("abc123", False)])
    with tb.group("Enter '12' in Phone and move focus to the next field: Validation error is shown"):
        known += check_values(page, "phone", [("12", False)])
    report_known(known)
