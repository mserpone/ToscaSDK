"""TC-88 General Ledger Overview (dashboard for company code 1710).

qTest: project 251591 (Tricentis One Testing), TC-88.
Opens the General Ledger Overview, sets its filters and checks that the dashboard cards
are shown.
Test data: display currency USD, key date 31 December of the current year, company code
1710, ledger 0L, Financial Statement Version 1799.
Locators are unverified (see fiori_common.py).
"""
from datetime import date

from fiori_common import choose_go, login, open_app, sign_out


def test_general_ledger_overview_dashboard(tb):
    key_date = date(date.today().year, 12, 31).strftime("%m/%d/%Y")

    with tb.step("Open the launchpad and log in"):
        page = login(tb)

    with tb.step("Open the app 'General Ledger Overview'"):
        open_app(page, "General Ledger Overview")
        for label in ["Display Currency", "Key Date", "Financial Statement Version",
                      "Ledger", "Company Code"]:
            page.element(text=label, visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Enter the filters and choose Go"):
        page.textbox(css="input[aria-label='Display Currency']").input("USD")
        page.textbox(css="input[aria-label='Key Date']").input(key_date)
        page.textbox(css="input[aria-label='Company Code']").input("1710")
        page.textbox(css="input[aria-label='Ledger']").input("0L")
        page.textbox(css="input[aria-label='Financial Statement Version']").input("1799")
        choose_go(page)

    with tb.step("The dashboard is visible"):
        page.element(text="G/L Account Balance", visible=True, index=1).verify(True, prop="Visible", timeout=30000)
        for group in ["Assets", "Liability and Equity", "PnL Result"]:
            page.element(text=group, visible=True, index=1).verify(True, prop="Visible")
        page.element(text="USD", visible=True, index=1).verify(True, prop="Visible")
        page.element(text="Quick Links", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Sign out"):
        sign_out(page)
