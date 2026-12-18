"""TC-296 Price Option - Price table displayed

qTest: project 251591 (Tricentis One Testing), TC-296, folder 14418245 (Triserv).

Scenario: All four plans are shown with their details.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
"""
from triserv_common import goto_price, open_vehicle_form


def test_price_option_price_table_displayed(tb):
    """TC-296 Price Option - Price table displayed

    All four plans are shown with their details.
    """
    with tb.group("Complete tabs 1-3 and open the Select Price Option tab: Silver, Gold, Platinum and Ultimate are displayed"):
        page = open_vehicle_form(tb, "automobile")
        goto_price(page)
        table = page.javascript("return document.getElementById('pricePlans').innerText.replace(/\\s+/g,' ')")
        for plan in ["Silver", "Gold", "Platinum", "Ultimate"]:
            assert plan in table, f"{plan} is not in the price table: {table}"
    with tb.group("Review each column: price per year, online claim, claims discount and worldwide cover are shown"):
        for row in ["Price per Year", "Online Claim", "Claims Discount", "Worldwide Cover"]:
            assert row in table, f"Row '{row}' is not in the price table: {table}"
