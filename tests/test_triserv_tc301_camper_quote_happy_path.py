"""TC-301 E2E - Camper quote happy path

qTest: project 251591 (Tricentis One Testing), TC-301, folder 14418245 (Triserv).

Scenario: Create and send a quote for a camper.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
"""
from triserv_common import run_happy_path


def test_camper_quote_happy_path(tb):
    """TC-301 E2E - Camper quote happy path

    Create and send a quote for a camper.
    """
    run_happy_path(tb, "camper", "Ultimate")
