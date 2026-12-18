"""TC-290 Product Data - Optional Products

qTest: project 251591 (Tricentis One Testing), TC-290, folder 14418245 (Triserv).

Scenario: Optional products can be selected.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
"""
from triserv_common import (
    click_label, fill_product, goto_product, is_checked, open_vehicle_form, silver_price, wait_prices,
)


def test_product_data_optional_products(tb):
    """TC-290 Product Data - Optional Products

    Optional products can be selected.
    """
    with tb.group("Complete Vehicle and Insurant Data and click Next to Enter Product Data"):
        page = open_vehicle_form(tb, "automobile")
        goto_product(page)
    with tb.group("Check Euro Protection and Legal Defense Insurance: both checkboxes remain checked"):
        click_label(page, "EuroProtection")
        click_label(page, "LegalDefenseInsurance")
        assert is_checked(page, "EuroProtection")
        assert is_checked(page, "LegalDefenseInsurance")
    with tb.group("Complete the tab and open Select Price Option: prices include the optional products"):
        fill_product(page, optional=False)
        page.button(id="nextselectpriceoption").click()
        wait_prices(page)
        with_options = silver_price(page)
        assert with_options > 0
        # With only one of the optional products the same quote is cheaper (the price table is only
        # calculated while at least one optional product is ticked).
        page.link(id="enterproductdata").click()
        click_label(page, "LegalDefenseInsurance")
        assert is_checked(page, "EuroProtection") and not is_checked(page, "LegalDefenseInsurance")
        page.link(id="selectpriceoption").click()
        wait_prices(page)
        assert silver_price(page) < with_options
