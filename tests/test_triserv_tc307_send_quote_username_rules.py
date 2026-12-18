"""TC-307 Send Quote - Username rules

qTest: project 251591 (Tricentis One Testing), TC-307, folder 14418245 (Triserv).

Scenario: Username length and allowed characters.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.

KNOWN DIFFERENCE between the manual test and the app (the test ends as an expected failure after checking all other values):
  - the app accepts a 4 character username (the manual test expects a minimum of 5)
"""
from triserv_common import (
    check_values,
    goto_send_quote,
    open_vehicle_form,
    report_known,
)


def test_send_quote_username_rules(tb):
    """TC-307 Send Quote - Username rules

    Username length and allowed characters.
    """
    known = []
    with tb.group("Open the app, click Automobile, complete tabs 1-4 with valid values (select Silver) and click Next to Send Quote"):
        page = open_vehicle_form(tb, "automobile")
        goto_send_quote(page, "automobile")
    with tb.group("Enter 'abcd' in Username and move focus to the next field: Validation error is shown"):
        known += check_values(page, "username", [("abcd", False, 'the app accepts a 4 character username (the manual test expects a minimum of 5)')])
    with tb.group("Enter 'abcde' in Username and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "username", [("abcde", True)])
    with tb.group("Enter 'user name' in Username and move focus to the next field: Validation error is shown"):
        known += check_values(page, "username", [("user name", False)])
    report_known(known)
