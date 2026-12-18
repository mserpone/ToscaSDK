"""TC-287 Price Option - Price recalculates with input

qTest: project 251591 (Tricentis One Testing), TC-287, folder 14418245 (Triserv).

Scenario: Prices change when the vehicle list price changes.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
"""
from triserv_common import (
    goto_price, open_vehicle_form, silver_price, wait_prices, wait_until,
)


def test_price_option_price_recalculates_with_input(tb):
    """TC-287 Price Option - Price recalculates with input

    Prices change when the vehicle list price changes.
    """
    with tb.group("Complete tabs 1-3 with List Price 35000, open Select Price Option and note the Silver price"):
        page = open_vehicle_form(tb, "automobile")
        goto_price(page)
        before = silver_price(page)
        assert before > 0
    with tb.group("Go back to Enter Vehicle Data and change List Price to 90000"):
        page.link(id="entervehicledata").click()
        page.textbox(id="listprice").input("90000")
        page.textbox(id="search_form").click()
    with tb.group("Return to Select Price Option: the Silver price is higher than before"):
        page.link(id="selectpriceoption").click()
        wait_prices(page)
        wait_until(page, f"document.querySelector('#pricePlans').innerText.replace(/,/g,'').indexOf('{before:.2f}') < 0",
                   message="the price table to be recalculated")
        assert silver_price(page) > before
