"""AC1 - Page load and step indicator.

Given the user navigates to Automobile Insurance, when the Enter Vehicle Data page
loads, then the correct step is highlighted and the breadcrumb is displayed.

"Highlighted" is not checked by class name, because the sample app's class names are
unverified. Scan the page to add that check.
"""
from vehicle_form import HOME_URL, MANDATORY_IDS

STEPS = ["Enter Vehicle Data", "Enter Insurant Data", "Enter Product Data",
         "Select Price Option", "Send Quote"]


def test_navigate_to_automobile_shows_enter_vehicle_data(tb):
    tb.open(HOME_URL)
    page = tb.web.page()

    with tb.step("Navigate to Automobile Insurance"):
        page.link(id="nav_automobile").click()
        page.combobox(id="make").verify(True, prop="Visible")

    with tb.step("The Enter Vehicle Data step is shown"):
        page.element(text="Enter Vehicle Data", visible=True, index=1).verify(True, prop="Visible")


def test_all_five_steps_are_listed(tb):
    """The quote is a 5-step process, so all five step names are present."""
    tb.open(HOME_URL)
    page = tb.web.page()
    page.link(id="nav_automobile").click()
    page.combobox(id="make").verify(True, prop="Visible")
    for step in STEPS:
        with tb.step(f"Step listed: {step}"):
            page.element(text=step, index=1).verify(True, prop="Exists")


def test_form_fields_and_next_button_are_shown(tb):
    tb.open(HOME_URL)
    page = tb.web.page()
    page.link(id="nav_automobile").click()
    for field_id in MANDATORY_IDS:
        with tb.step(f"Field shown: {field_id}"):
            page.element(id=field_id).verify(True, prop="Visible")
    with tb.step("Next button shown"):
        page.button(id="nextenterinsurantdata").verify(True, prop="Visible")
