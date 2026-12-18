"""TC-278 E2E - Automobile quote happy path

qTest: project 251591 (Tricentis One Testing), TC-278, folder 14418245 (Triserv).

Scenario: Create and send a quote for an automobile through all five tabs.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
"""
from triserv_common import run_happy_path


def test_automobile_quote_happy_path(tb):
    """TC-278 E2E - Automobile quote happy path

    Create and send a quote for an automobile through all five tabs.
    """
    run_happy_path(tb, "automobile", "Silver")
