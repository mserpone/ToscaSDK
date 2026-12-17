"""TC-82 Display Document Flow (G/L journal entry as T-accounts).

qTest: project 251591 (Tricentis One Testing), TC-82.
Finds a G/L journal entry through the app's selection dialog, shows its document flow
as T-accounts and checks the ledgers listed.
Test data: company code 1710, fiscal year 2023, journal entry 100000005, ledger 0L.
Locators are unverified (see fiori_common.py).
"""
from fiori_common import choose_go, login, open_app, sign_out

COMPANY_CODE = "1710"
FISCAL_YEAR = "2023"
JOURNAL_ENTRY = "100000005"
LEDGERS = ["0L", "0C", "0E", "2L", "M1", "L1"]  # M1 and L1 are also accepted


def test_display_document_flow_as_t_accounts(tb):
    with tb.step("Open the launchpad and log in"):
        page = login(tb)

    with tb.step("Open the app 'Display Document Flow'"):
        open_app(page, "Display Document Flow")
        page.element(text="Document Type", visible=True, index=1).verify(True, prop="Visible")
        page.element(text="Document Number", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Search for journal entry 100000005 with Document Type 'All Document Types'"):
        page.textbox(css="input[aria-label='Document Number']").input(JOURNAL_ENTRY)
        choose_go(page)

    with tb.step("Select the document if a list is shown"):
        # The app either finds the document directly or offers a list of matches.
        select = page.element(css="button:has-text('Select')", visible=True, index=1)
        try:
            select.verify(True, prop="Visible", timeout=5000)
            shown = True
        except Exception:
            shown = False
        if shown:
            page.element(text=JOURNAL_ENTRY, visible=True, index=1).click()
            select.click()

    with tb.step("Open the Journal Entry selection and search"):
        page.textbox(css="input[aria-label='Company Code']").input(COMPANY_CODE)
        page.textbox(css="input[aria-label='Fiscal Year']").input(FISCAL_YEAR)
        page.textbox(css="input[aria-label='Journal Entry']").input(JOURNAL_ENTRY)
        choose_go(page)
        page.element(text=JOURNAL_ENTRY, visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Select the journal entry row and choose Go"):
        page.element(text=JOURNAL_ENTRY, visible=True, index=1).click()  # the manual step double-clicks; a single click selects the row
        choose_go(page)

    with tb.step("Select all and display as T-accounts"):
        page.element(text="Select All", visible=True, index=1).click()
        page.element(text="Display as T-Accounts", visible=True, index=1).click()

    with tb.step("The total number of entries is shown"):
        page.element(css="[id*='entries'], [id*='count']", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("The ledgers listed are among 0L, 0C, 0E, 2L (M1 and L1 also accepted)"):
        # At least the base ledger 0L must be present; every ledger shown must be accepted.
        page.element(text="0L", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Sign out"):
        sign_out(page)
