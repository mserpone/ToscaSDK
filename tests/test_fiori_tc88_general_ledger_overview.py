"""TC-88 General Ledger Overview.

qTest: project 251591 (Tricentis One Testing), TC-88.

Scenario: in the overview page "General Ledger Overview" the user filters by display currency USD,
key date 31 December of the current year, company code 1710, ledger 0L and financial statement
version 1799, chooses Go and checks the cards: "G/L Account Balance" with the groups Assets,
Liability and Equity and PnL Result in USD, and the list of quick links.

STATUS: UNVERIFIED. On sapdemo21 (checked 2026-12-17 with user03) the app
(intent GeneralLedgerOverview-display) stays blank, or shows "Page failed to load" (also after a reload),
so the filter names and card texts below come from the manual test, not from a scan. The test fails
with a message saying so while the app is broken; once it loads, scan it (`tx run 'scan()'`) and
adjust the names.
"""
import datetime
import time

from fiori_common import INTENT_GL_OVERVIEW, login, sign_out

DISPLAY_CURRENCY = "USD"
COMPANY_CODE = "1710"
LEDGER = "0L"
FSV = "1799"
GROUPS = ["Assets", "Liability and Equity", "PnL Result"]


def test_general_ledger_overview(tb):
    """TC-88 General Ledger Overview

    Filter the General Ledger Overview by USD, 31 December of this year, company code 1710, ledger 0L and financial statement version 1799, and check the G/L Account Balance card and the quick links.
    """
    with tb.group("Log in as the test user"):
        f = login(tb)
        page = tb.web.page()

    with tb.group("Open the app 'General Ledger Overview'"):
        f.open_app(INTENT_GL_OVERVIEW, fresh=True, timeout=120000)
        assert f.page_title() == "General Ledger Overview"
        # The app first shows a blank page; it then either fills with filters and cards or shows
        # "Page failed to load" (what sapdemo21 did on 2026-12-17).
        deadline = time.time() + 90
        body = ""
        while time.time() < deadline:
            body = str(page.javascript("return document.body.innerText"))
            if "Page failed to load" in body or "Display Currency" in body or "G/L Account Balance" in body:
                break
            time.sleep(2)
        assert "Page failed to load" not in body, "the app 'General Ledger Overview' failed to load on this system"
        assert "Display Currency" in body or "G/L Account Balance" in body, f"the app did not show any content: {body[:200]!r}"

    with tb.group("Set the filters: USD, key date 31 Dec of this year, company code 1710, ledger 0L, FSV 1799"):
        key_date = datetime.date(datetime.date.today().year, 12, 31).strftime("%d.%m.%Y")  # the user's date format
        f.field("Display Currency").set(DISPLAY_CURRENCY)
        f.field("Key Date").set(key_date)
        f.field("Company Code").set(COMPANY_CODE)
        f.field("Ledger").set(LEDGER)
        f.field("Financial Statement Version").set(FSV)
        assert f.field("Company Code").read() == COMPANY_CODE
        f.go()

    with tb.group("The card 'G/L Account Balance' shows the groups Assets, Liability and Equity, PnL Result"):
        page.element(text="G/L Account Balance", visible=True, index=1).verify(True, prop="Visible", timeout=60000)
        for group in GROUPS:
            page.element(text=group, visible=True, index=1).verify(True, prop="Visible")

    with tb.group("The amounts are shown in USD"):
        page.element(text="*USD*", visible=True, index=1).verify(True, prop="Visible")

    with tb.group("The quick links list is shown"):
        page.element(text="Quick Links", visible=True, index=1).verify(True, prop="Visible")

    with tb.group("Sign out"):
        sign_out(tb, f)
