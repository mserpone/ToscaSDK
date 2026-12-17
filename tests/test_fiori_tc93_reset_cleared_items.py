"""TC-93 Reset Cleared Items (CHANGES DATA).

qTest: project 251591 (Tricentis One Testing), TC-93.

Scenario: in "Reset Cleared Items" the user filters company code 1710, fiscal year of the clearing
journal entry = the current year and posting date = the first day of the current month, chooses Go,
selects the first line item, chooses "Reset and Reverse", enters the reversal reason
"P1 MANUAL DATA ENTRY ERROR" and confirms. The message "Document [number] was posted in company
code 1710" is shown and confirmed.

This test changes SAP data: it is skipped unless FIORI_ALLOW_DATA_CHANGES=1.

STATUS: UNVERIFIED. On sapdemo21 (checked 2026-12-17 with user03) the app
(intent ClearingAccountingDocument-resetClearedItems) stays on its loading spinner for over a minute,
so the filter, button and dialog names below come from the manual test and the pack's naming rules,
not from a scan. Scan the app once it loads and adjust the names before running with data changes on.
"""
import datetime
import re

from fiori_common import INTENT_RESET_CLEARED_ITEMS, login, require_data_changes, sign_out

COMPANY_CODE = "1710"
REVERSAL_REASON = "P1 MANUAL DATA ENTRY ERROR"


def test_reset_cleared_items(tb):
    """TC-93 Reset Cleared Items

    Reset and reverse the first cleared line item of company code 1710 (clearing fiscal year this year, posting date first of this month) with reversal reason P1 and confirm the posting message. Changes data.
    """
    require_data_changes()  # skip first: nothing is opened for a run that may not change data

    with tb.group("Log in as the test user"):
        f = login(tb)
        page = tb.web.page()

    with tb.group("Open the app 'Reset Cleared Items'"):
        f.open_app(INTENT_RESET_CLEARED_ITEMS, fresh=True, timeout=180000)
        assert f.page_title() == "Reset Cleared Items"

    with tb.group("Filter: company code 1710, clearing fiscal year this year, posting date first day of this month"):
        today = datetime.date.today()
        f.field("Company Code").set(COMPANY_CODE)
        f.field("Fiscal Year of Clearing Journal Entry").set(str(today.year))
        f.field("Posting Date").set(today.replace(day=1).strftime("%d.%m.%Y"))  # the user's date format
        f.go()

    with tb.group("At least one line item is found"):
        items = f.virtual_grid("Line Items")
        assert items.count() >= 1, "no cleared line item found for the filter"

    with tb.group("Select the first line item and choose 'Reset and Reverse'"):
        items.select(1)
        f.action("Reset and Reverse").click()

    with tb.group("Enter the reversal reason and confirm"):
        dialog = f.dialog("Reset and Reverse")
        dialog.field("Reversal Reason").set(REVERSAL_REASON)
        dialog.action("OK").click()

    with tb.group("The message 'Document ... was posted in company code 1710' is shown; confirm it"):
        message = f.dialog("Success").read()
        assert re.search(rf"Document \d+ was posted in company code {COMPANY_CODE}", message), message
        f.dialog("Success").action("OK").click()

    with tb.group("Sign out"):
        sign_out(tb, f)
