"""TC-295 E2E - Motorcycle quote happy path

qTest: project 251591 (Tricentis One Testing), TC-295, folder 14418245 (Triserv).

Scenario: Create and send a quote for a motorcycle.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
NOTE: the motorcycle form has no Fuel Type and no License Plate Number field, so those two values of the manual test are not entered; Number of Seats uses the motorcycle list (1 to 3).
"""
from triserv_common import run_happy_path


def test_motorcycle_quote_happy_path(tb):
    """TC-295 E2E - Motorcycle quote happy path

    Create and send a quote for a motorcycle.
    """
    run_happy_path(tb, "motorcycle", "Platinum")
