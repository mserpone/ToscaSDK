"""TC-312 Vehicle Data - License Plate invalid input

qTest: project 251591 (Tricentis One Testing), TC-312, folder 14418245 (Triserv).

Scenario: Reject over-long or special-character plate numbers.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.

KNOWN DIFFERENCE between the manual test and the app (the test ends as an expected failure after checking all other values):
  - the app accepts special characters such as # and ! in the License Plate Number
"""
from triserv_common import (
    check_values,
    open_vehicle_form,
    report_known,
)


def test_vehicle_data_license_plate_invalid_input(tb):
    """TC-312 Vehicle Data - License Plate invalid input

    Reject over-long or special-character plate numbers.
    """
    known = []
    with tb.group("Open the app and click Automobile"):
        page = open_vehicle_form(tb, "automobile")
    with tb.group("Enter 'ABCDEFGHIJKL' in License Plate Number and move focus to the next field: Validation error is shown"):
        known += check_values(page, "licenseplatenumber", [("ABCDEFGHIJKL", False)])
    with tb.group("Enter 'AB#12!' in License Plate Number and move focus to the next field: Validation error is shown"):
        known += check_values(page, "licenseplatenumber", [("AB#12!", False, 'the app accepts special characters such as # and ! in the License Plate Number')])
    report_known(known)
