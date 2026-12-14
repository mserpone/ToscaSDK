"""AC1 - Page load and step indicator.

Given the user navigates to Automobile Insurance, when the Enter Vehicle Data page
loads, then the correct step is highlighted and the breadcrumb is displayed.

Lowest-confidence locators of the set: "highlighted" is not checked by class name
because the sample app's class names are unverified. Scan the page to add that check.
"""
from vehicle_page import HOME_URL


def test_enter_vehicle_data_page_loads(tb):
    tb.open(HOME_URL)
    page = tb.web.page()

    with tb.step("Navigate to Automobile Insurance"):
        page.link(id="nav_automobile").click()
        page.combobox(id="make").verify(True, prop="Visible")

    with tb.step("The Enter Vehicle Data step is shown"):
        page.element(text="Enter Vehicle Data", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("The other steps of the 5-step process are listed"):
        for step in ("Enter Insurant Data", "Enter Product Data", "Select Price Option", "Send Quote"):
            page.element(text=step, index=1).verify(True, prop="Exists")

    with tb.step("The Next button is shown"):
        page.button(id="nextenterinsurantdata").verify(True, prop="Visible")
