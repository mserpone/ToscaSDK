"""TC-289 E2E - Truck quote happy path

qTest: project 251591 (Tricentis One Testing), TC-289, folder 14418245 (Triserv).

Scenario: Create and send a quote for a truck.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
"""
from triserv_common import run_happy_path


def test_truck_quote_happy_path(tb):
    """TC-289 E2E - Truck quote happy path

    Create and send a quote for a truck.
    """
    run_happy_path(tb, "truck", "Gold")
