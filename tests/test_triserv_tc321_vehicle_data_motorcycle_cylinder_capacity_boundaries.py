"""TC-321 Vehicle Data - Motorcycle Cylinder Capacity boundaries

qTest: project 251591 (Tricentis One Testing), TC-321, folder 14418245 (Triserv).

Scenario: Check Cylinder Capacity (ccm) limits.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
The app marks a field valid or invalid on its wrapper (class "valid"/"invalid"); the test reads that.
"""
from triserv_common import (
    check_values,
    open_vehicle_form,
    report_known,
)


def test_vehicle_data_motorcycle_cylinder_capacity_boundaries(tb):
    """TC-321 Vehicle Data - Motorcycle Cylinder Capacity boundaries

    Check Cylinder Capacity (ccm) limits.
    """
    known = []
    with tb.group("Open the app and click Motorcycle"):
        page = open_vehicle_form(tb, "motorcycle")
    with tb.group("Enter '1' in Cylinder Capacity and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "cylindercapacity", [("1", True)])
    with tb.group("Enter '0' in Cylinder Capacity and move focus to the next field: Validation error is shown"):
        known += check_values(page, "cylindercapacity", [("0", False)])
    with tb.group("Enter '2000' in Cylinder Capacity and move focus to the next field: Value accepted; no validation error is shown"):
        known += check_values(page, "cylindercapacity", [("2000", True)])
    with tb.group("Enter '2001' in Cylinder Capacity and move focus to the next field: Validation error is shown"):
        known += check_values(page, "cylindercapacity", [("2001", False)])
    report_known(known)
