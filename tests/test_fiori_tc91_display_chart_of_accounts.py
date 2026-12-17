"""TC-91 Display Chart of Accounts (Manage Chart of Accounts).

qTest: project 251591 (Tricentis One Testing), TC-91.
Opens Manage Chart of Accounts, finds a Financial Statement Version and a chart of
accounts, and checks an account in the company code view.
Test data: Financial Statement Version 1799, chart of accounts YCOA, company code 1710,
account 11002080.
Locators are unverified (see fiori_common.py).
"""
from fiori_common import login, open_app, sign_out


def filter_column(page, column, value):
    """Open the column header menu (the manual step right-clicks it), then Settings > Filter."""
    page.element(css=f"th:has-text('{column}')", visible=True, index=1).click()
    page.element(text="Settings", visible=True, index=1).click()
    page.element(text="Filter", visible=True, index=1).click()
    page.textbox(css="input[aria-label='Filter value'], input[placeholder*='Filter']").input(value)
    page.element(css="button:has-text('OK')", visible=True, index=1).click()


def test_display_chart_of_accounts(tb):
    with tb.step("Open the launchpad and log in"):
        page = login(tb)

    with tb.step("Open the app 'Manage Chart of Accounts'"):
        open_app(page, "Manage Chart of Accounts")
        for tab in ["Financial Statement Versions", "Chart of Accounts", "Unassigned Accounts"]:
            page.element(text=tab, visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Filter the Financial Statement Versions tab by ID 1799"):
        page.element(text="Financial Statement Versions", visible=True, index=1).click()
        filter_column(page, "ID", "1799")
        page.element(text="1799", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Open the details of version 1799"):
        page.element(css="[class*='navigation'], [title='Navigation']", visible=True, index=1).click()
        page.element(text="1799", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Open the 'Unassigned Accounts' tab"):
        page.element(text="Unassigned Accounts", visible=True, index=1).click()
        page.element(css="table", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Go back, filter the Chart of Accounts tab by YCOA and open its details"):
        page.element(css="button[title='Back'], [id*='backBtn']", visible=True, index=1).click()
        page.element(text="Chart of Accounts", visible=True, index=1).click()
        filter_column(page, "ID", "YCOA")
        page.element(css="[class*='navigation'], [title='Navigation']", visible=True, index=1).click()
        page.element(text="YCOA", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Switch to the 'Company Code View' and enter company code 1710"):
        page.element(text="Company Code View", visible=True, index=1).click()
        page.textbox(css="input[aria-label='Company Code']").input("1710")
        page.element(text="1710", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Filter the Account column by 11002080"):
        filter_column(page, "Account", "11002080")

    with tb.step("Account 11002080 is displayed"):
        page.element(text="11002080", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Sign out"):
        sign_out(page)
