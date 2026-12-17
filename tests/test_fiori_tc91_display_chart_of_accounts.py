"""TC-91 Display Chart of Accounts (Manage Chart of Accounts).

qTest: project 251591 (Tricentis One Testing), TC-91.

Scenario: in "Manage Chart of Accounts" the user looks at the tabs Financial Statement Versions and
Chart of Accounts, filters the financial statement versions by ID 1799 and opens its details
(with the Unassigned Accounts tab), goes back, filters the charts of accounts by ID YCOA, opens
its details, switches to the Company Code View for company code 1710 and filters account 11002080,
which must be displayed.

Verified live (sapui5-fiori pack, sapdemo21): intent ChartOfAccounts-manage. The page tabs are
plain UI5 tabs, so they are driven with a typed finder on role=tab; the list search box is
confirmed with Enter.
"""
from fiori_common import INTENT_CHART_OF_ACCOUNTS, login, sign_out, wait_for_count_at_most, wait_for_rows

FSV_ID = "1799"
CHART_ID = "YCOA"
COMPANY_CODE = "1710"
ACCOUNT = "11002080"
SEARCH_BOX = "input[id*='searchField'], input[type='search']"


def tab(page, name):
    return page.element(css="[role='tab']", text=f"*{name}*", visible=True, index=1)


def selected_tab(page):
    return str(page.javascript(
        "return Array.from(document.querySelectorAll('[role=tab][aria-selected=true]')).map(e => e.innerText).join('|')"
    )).upper()


def search(page, text):
    page.textbox(css=SEARCH_BOX, visible=True, index=1).input(text, then="ENTER")


def test_display_chart_of_accounts(tb):
    """TC-91 Display Chart of Accounts

    In Manage Chart of Accounts open financial statement version 1799 (with its Unassigned Accounts tab) and chart of accounts YCOA, switch to the Company Code View for 1710 and find account 11002080.
    """
    with tb.group("Log in as the test user"):
        f = login(tb)
        page = tb.web.page()

    with tb.group("Open the app 'Manage Chart of Accounts' and check its tabs"):
        f.open_app(INTENT_CHART_OF_ACCOUNTS, fresh=True, timeout=120000)
        assert f.page_title() == "Manage Chart of Accounts"
        tab(page, "Financial Statement Versions").verify(True, prop="Visible")
        tab(page, "Chart of Accounts").verify(True, prop="Visible")
        assert wait_for_rows(f, "Items", 2).count() > 1  # all financial statement versions

    with tb.group("Filter the financial statement versions by ID 1799 and open its details"):
        search(page, FSV_ID)
        versions = f.virtual_grid("Items")
        page.element(text="Items (1)", visible=True, index=1).verify(True, prop="Visible", timeout=30000)
        versions.row(where={"ID": FSV_ID}).cell("ID").click()
        page.element(text=f"{FSV_ID} (*", visible=True, index=1).verify(True, prop="Visible", timeout=30000)
        assert f.page_title() == "Financial Statement Version"

    with tb.group("Open the Unassigned Accounts tab"):
        tab(page, "Unassigned Accounts").click()
        assert "UNASSIGNED ACCOUNTS" in selected_tab(page)

    with tb.group("Back to the list"):
        f.back()
        tab(page, "Chart of Accounts").verify(True, prop="Visible", timeout=30000)
        assert f.page_title() == "Manage Chart of Accounts"

    with tb.group("Filter the charts of accounts by ID YCOA and open its details"):
        tab(page, "Chart of Accounts").click()
        assert "CHART OF ACCOUNTS" in selected_tab(page)
        search(page, CHART_ID)
        charts = f.virtual_grid("Items")
        page.element(text="Items (1)", visible=True, index=1).verify(True, prop="Visible", timeout=30000)
        charts.row(where={"ID": CHART_ID}).cell("ID").click()
        page.element(text=f"{CHART_ID} (*", visible=True, index=1).verify(True, prop="Visible", timeout=30000)

    with tb.group("Switch to the Company Code View for company code 1710"):
        f.action("Company Code View").click()
        f.field("Company Code").set(COMPANY_CODE)
        accounts = wait_for_rows(f, "Table", 2, timeout=60)
        assert accounts.count() > 1, "company code 1710 should list its G/L accounts"

    with tb.group("Filter account 11002080: it is displayed"):
        search(page, ACCOUNT)
        accounts = f.virtual_grid("Table")
        assert wait_for_count_at_most(accounts, 1) == 1, "the account filter should leave one account"
        row = accounts.row(where={"Account": ACCOUNT})
        assert row.values["Company Code"] == COMPANY_CODE
        assert row.values["G/L Account Description"]  # the account has a description

    with tb.group("Sign out"):
        sign_out(tb, f)
