"""TC-315 Vehicle Data - Truck Payload boundaries

qTest: project 251591 (Tricentis One Testing), TC-315, folder 14418245 (Triserv).

Scenario: Check Payload (kg) limits for Truck.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.
"""
from triserv_common import (
    check_values,
    open_vehicle_form,
    report_known,
)


def test_vehicle_data_truck_payload_boundaries(tb):
    """TC-315 Vehicle Data - Truck Payload boundaries

    Check Payload (kg) limits for Truck.
    """
    known = []
    with tb.group("Open the app and click Truck"):
        page = open_vehicle_form(tb, "truck")
    with tb.group("Enter '1' in Payload and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "payload", [("1", True)])
    with tb.group("Enter '0' in Payload and move focus to the next field: Validation error is shown"):
        known += check_values(page, "payload", [("0", False)])
    with tb.group("Enter '1000' in Payload and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "payload", [("1000", True)])
    with tb.group("Enter '1001' in Payload and move focus to the next field: Validation error is shown"):
        known += check_values(page, "payload", [("1001", False)])
    report_known(known)
