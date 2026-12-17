"""TC-93 Reset Cleared Items.

qTest: project 251591 (Tricentis One Testing), TC-93.
Resets cleared items of a G/L account.

THIS TEST CHANGES DATA: it resets a cleared document and posts a reversal. It is skipped
unless FIORI_ALLOW_DATA_CHANGES=1 is set for the run.

Test data: company code 1710, fiscal year of clearing journal entry = current year,
posting date = first day of the current month, reversal reason 'P1 MANUAL DATA ENTRY
ERROR'. Date format below is MM/DD/YYYY; change it if the test user's profile differs.
Locators are unverified (see fiori_common.py).
"""
from datetime import date

from fiori_common import choose_go, login, open_app, require_data_changes, sign_out


def test_reset_cleared_items(tb):
    require_data_changes()
    today = date.today()
    first_of_month = today.replace(day=1).strftime("%m/%d/%Y")

    with tb.step("Open the launchpad and log in"):
        page = login(tb)

    with tb.step("Open the app 'Reset Cleared Items'"):
        open_app(page, "Reset Cleared Items")
        for label in ["Company Code", "Fiscal Year of Clearing Journal Entry", "Posting Date"]:
            page.element(text=label, visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Enter the filters and choose Go"):
        page.textbox(css="input[aria-label='Company Code']").input("1710")
        page.textbox(css="input[aria-label='Fiscal Year of Clearing Journal Entry']").input(str(today.year))
        page.textbox(css="input[aria-label='Posting Date']").input(first_of_month)
        choose_go(page)
        # At least one cleared line item is listed.
        page.element(css="tr[role='row'] [role='checkbox'], tbody tr", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Select the first line item"):
        page.element(css="tbody tr [role='checkbox']", visible=True, index=1).click()
        page.element(css="button:has-text('Reset and Reverse')", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Choose 'Reset and Reverse'"):
        page.element(css="button:has-text('Reset and Reverse')", visible=True, index=1).click()
        page.element(text="Reversal Reason", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Select the reversal reason and choose OK"):
        page.combobox(css="input[aria-label='Reversal Reason']").input("P1 MANUAL DATA ENTRY ERROR")
        page.element(css="button:has-text('OK')", visible=True, index=1).click()

    with tb.step("The success message reads 'Document [number] was posted in company code 1710'"):
        # The document number differs per run, so only the fixed part of the message is checked.
        page.element(text="was posted in company code 1710", visible=True, index=1).verify(
            True, prop="Visible", timeout=30000)
        page.element(css="button:has-text('OK')", visible=True, index=1).click()

    with tb.step("Sign out"):
        sign_out(page)
