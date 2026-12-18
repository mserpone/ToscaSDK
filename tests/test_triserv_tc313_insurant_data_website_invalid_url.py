"""TC-313 Insurant Data - Website invalid URL

qTest: project 251591 (Tricentis One Testing), TC-313, folder 14418245 (Triserv).

Scenario: Optional Website field still validates format.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.
"""
from triserv_common import (
    check_values,
    goto_insurant,
    open_vehicle_form,
    report_known,
)


def test_insurant_data_website_invalid_url(tb):
    """TC-313 Insurant Data - Website invalid URL

    Optional Website field still validates format.
    """
    known = []
    with tb.group("Open the app, click Automobile, complete Enter Vehicle Data and click Next"):
        page = open_vehicle_form(tb, "automobile")
        goto_insurant(page, "automobile")
    with tb.group("Enter 'www' in Website and move focus to the next field: Validation error is shown"):
        known += check_values(page, "website", [("www", False)])
    with tb.group("Enter 'http:/bad' in Website and move focus to the next field: Validation error is shown"):
        known += check_values(page, "website", [("http:/bad", False)])
    with tb.group("Enter 'https://example.com' in Website and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "website", [("https://example.com", True)])
    report_known(known)
