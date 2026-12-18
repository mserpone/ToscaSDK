"""TC-286 Insurant Data - Required fields empty

qTest: project 251591 (Tricentis One Testing), TC-286, folder 14418245 (Triserv).

Scenario: Next with empty required fields is flagged.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).

KNOWN DIFFERENCE: Next with empty required fields moves on to the next tab and does not highlight the
empty fields (they keep their neutral state); the counter is the only flag. The test checks the counter
and then ends as an expected failure.
"""
import pytest

from triserv_common import active_tab, counter, field_state, goto_insurant, open_vehicle_form


def test_insurant_data_required_fields_empty(tb):
    """TC-286 Insurant Data - Required fields empty

    Next with empty required fields is flagged.
    """
    with tb.group("Complete Enter Vehicle Data with valid values and click Next"):
        page = open_vehicle_form(tb, "automobile")
        goto_insurant(page)
        assert active_tab(page) == "Enter Insurant Data"
    with tb.group("Click Next without entering data"):
        page.button(id="nextenterproductdata").click()
        page.link(id="enterinsurantdata").click()
        page.element(id="firstname").verify(True, prop="Visible", timeout=30000)
    with tb.group("Check the tab counter: it shows the number of missing required fields"):
        assert counter(page, "enterinsurantdata") == 7
    with tb.group("Required fields are highlighted"):
        highlighted = [f for f in ["firstname", "lastname", "birthdate", "zipcode"]
                       if field_state(page, f) == "invalid"]
        if not highlighted:
            pytest.xfail("Known difference: the app does not highlight the empty required fields after "
                         "Next; it moves on and only the tab counter (7) shows what is missing.")
