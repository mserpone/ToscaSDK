"""TC-284 Product Data - Dropdown selections

qTest: project 251591 (Tricentis One Testing), TC-284, folder 14418245 (Triserv).

Scenario: Insurance Sum, Merit Rating and Damage Insurance can be selected.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
"""
from triserv_common import counter, goto_product, open_vehicle_form, selected_text


def test_product_data_dropdown_selections(tb):
    """TC-284 Product Data - Dropdown selections

    Insurance Sum, Merit Rating and Damage Insurance can be selected.
    """
    with tb.group("Complete Vehicle and Insurant Data and click Next to Enter Product Data"):
        page = open_vehicle_form(tb, "automobile")
        goto_product(page)
        before = counter(page, "enterproductdata")
    with tb.group("Select Insurance Sum 5.000.000,00"):
        page.combobox(id="insurancesum").input("5.000.000,00")
        assert selected_text(page, "insurancesum") == "5.000.000,00"
    with tb.group("Select Merit Rating Bonus 1"):
        page.combobox(id="meritrating").input("Bonus 1")
        assert selected_text(page, "meritrating") == "Bonus 1"
    with tb.group("Select Damage Insurance Full Coverage: the counter reflects the completed fields"):
        page.combobox(id="damageinsurance").input("Full Coverage")
        assert selected_text(page, "damageinsurance") == "Full Coverage"
        assert counter(page, "enterproductdata") == before - 3
