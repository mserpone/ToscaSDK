"""TC-94 Display Journal Entries in T-Account View.

qTest: project 251591 (Tricentis One Testing), TC-94.
Shows a journal entry as T-accounts and checks the debit and credit colour markers.
Test data: journal entry 100000006, company code 1710, fiscal year 2023, ledger 0L.
Locators are unverified (see fiori_common.py).
"""
from fiori_common import choose_go, login, open_app, sign_out


def test_display_journal_entries_in_t_account_view(tb):
    with tb.step("Open the launchpad and log in"):
        page = login(tb)

    with tb.step("Open the app 'Display Journal Entries - In T-Account View'"):
        open_app(page, "Display Journal Entries - In T-Account View")
        for label in ["Journal Entry", "Company Code", "Fiscal Year", "Ledger"]:
            page.element(text=label, visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Enter the journal entry data and choose Go"):
        page.textbox(css="input[aria-label='Journal Entry']").input("100000006")
        page.textbox(css="input[aria-label='Company Code']").input("1710")
        page.textbox(css="input[aria-label='Fiscal Year']").input("2023")
        page.textbox(css="input[aria-label='Ledger']").input("0L")
        choose_go(page)
        page.element(text="100000006", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Select all journal entry items, choose OK and then Go"):
        page.element(css="[aria-label='Select All']", visible=True, index=1).click()
        page.element(css="button:has-text('OK')", visible=True, index=1).click()
        choose_go(page)
        page.element(css="[class*='TAccount'], [id*='taccount' i]", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Debit and credit items show their colour markers"):
        # Class names are unverified; scan the page and tighten these two locators.
        page.element(css="[class*='debit' i]", visible=True, index=1).verify(True, prop="Exists")
        page.element(css="[class*='credit' i]", visible=True, index=1).verify(True, prop="Exists")

    with tb.step("Toggle to the table view"):
        page.element(css="[title*='Table' i], button:has-text('Table')", visible=True, index=1).click()
        page.element(css="table", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Sign out"):
        sign_out(page)
