"""TC-624 Manage Business Partner Master Data.

qTest: project 251591 (Tricentis One Testing), TC-624.
Finds a business partner and adds a business partner role to it.

THIS TEST CHANGES DATA: it adds role TR0152 to business partner 55555, and the role stays
on the partner. It is skipped unless FIORI_ALLOW_DATA_CHANGES=1 is set for the run.

Test data: business partner 55555 (Risk BP), business partner role TR0152.
Locators are unverified (see fiori_common.py).
"""
from fiori_common import choose_go, login, open_app, require_data_changes, sign_out

BUSINESS_PARTNER = "55555"
ROLE = "TR0152"


def test_add_role_to_business_partner(tb):
    require_data_changes()

    with tb.step("Open the launchpad and log in"):
        page = login(tb)

    with tb.step("Open the app 'Manage Business Partner Master Data'"):
        open_app(page, "Manage Business Partner Master Data")
        page.element(text="Business Partner", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Search for business partner 55555"):
        page.textbox(css="input[aria-label='Business Partner']").input(BUSINESS_PARTNER)
        choose_go(page)
        page.element(text=BUSINESS_PARTNER, visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Open the object page of business partner 55555"):
        page.element(text=BUSINESS_PARTNER, visible=True, index=1).click()
        page.element(text="Roles", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Open the Roles tab and choose Edit"):
        page.element(text="Roles", visible=True, index=1).click()
        page.element(css="button:has-text('Edit')", visible=True, index=1).click()

    with tb.step("In the Roles list choose Create"):
        page.element(css="button:has-text('Create')", visible=True, index=1).click()

    with tb.step("Enter Business Partner Role TR0152 and choose Save"):
        page.textbox(css="input[aria-label='Business Partner Role']").input(ROLE)
        page.element(css="button:has-text('Save')", visible=True, index=1).click()
        page.element(text=ROLE, visible=True, index=1).verify(True, prop="Visible", timeout=30000)

    with tb.step("Sign out"):
        sign_out(page)
