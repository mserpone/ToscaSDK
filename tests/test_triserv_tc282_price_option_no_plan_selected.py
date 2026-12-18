"""TC-282 Price Option - No plan selected

qTest: project 251591 (Tricentis One Testing), TC-282, folder 14418245 (Triserv).

Scenario: A plan must be chosen before continuing.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
"""
from triserv_common import active_tab, counter, goto_price, open_vehicle_form, visible


def test_price_option_no_plan_selected(tb):
    """TC-282 Price Option - No plan selected

    A plan must be chosen before continuing.
    """
    with tb.group("Complete tabs 1-3 with valid data and open Select Price Option"):
        page = open_vehicle_form(tb, "automobile")
        goto_price(page)
        assert active_tab(page) == "Select Price Option"
    with tb.group("Click Next without selecting a plan: the user cannot complete the quote; counter stays at 1"):
        assert counter(page, "selectpriceoption") == 1
        if visible(page, "nextsendquote"):
            page.button(id="nextsendquote").click()
        assert active_tab(page) == "Select Price Option", "The app moved on without a chosen plan"
        assert counter(page, "selectpriceoption") == 1
