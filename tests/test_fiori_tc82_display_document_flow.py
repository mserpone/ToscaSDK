"""TC-82 Display Document Flow (G/L journal entry as T-accounts).

qTest: project 251591 (Tricentis One Testing), TC-82.

Scenario: a finance user finds journal entry 100000005 in the app "Display Document Flow", first
through the document number with "All Document Types" (the app lists every ledger/company code
that has this number and the user picks one), then through the Journal Entry selection
(company code, fiscal year, journal entry; one row per ledger). The user ticks Select All, chooses
"Display as T-Accounts", notes how many entries are shown and checks the ledgers.

Verified live (sapdemo21): intent AccountingDocument-flowDisplay, value help dialogs, the 4 ledger
rows and the hand-over to "Display Journal Entries - In T-Account View".
DATA NOTE: the manual test names company code 1710. On this system journal entry 100000005 exists
for fiscal year 2023 only in company code 1000 (1710 has it for 2016, 2017 and 2019), so this test
uses company code 1000. Change COMPANY_CODE if your system differs.
"""
import pytest

from fiori_common import INTENT_DOCUMENT_FLOW, login, sign_out, wait_dialog_closed, wait_for_rows, wait_for_title

COMPANY_CODE = "1000"
FISCAL_YEAR = "2023"
JOURNAL_ENTRY = "100000005"
ACCEPTED_LEDGERS = {"0L", "0C", "0E", "2L", "M1", "L1"}
DOC_NUMBER_DIALOG = "Select: Document Number"
JE_DIALOG = "Select: Journal Entry"
# Stable part of the filter field ids (the dialog repeats the ids of the filter bar behind it).
DIALOG_JE_INPUT = "div.sapMDialog input[id$='filterItemControl_BASIC-AccountingDocument-inner']"


def test_display_document_flow_as_t_accounts(tb):
    """TC-82 Display Document Flow

    Find journal entry 100000005 in Display Document Flow by document number and by journal entry selection, show it as T-accounts and check the four ledgers 0L, 0C, 0E and 2L.
    """
    page = tb.web.page()
    f = None
    with tb.group("Log in as the test user"):
        f = login(tb)
        page = tb.web.page()

    with tb.group("Open the app 'Display Document Flow'"):
        f.open_app(INTENT_DOCUMENT_FLOW, fresh=True, timeout=120000)
        assert "Display Document Flow" in f.page_title()
        assert f.field("Document Type").read() == "All Document Types"
        f.field("Document Number").read()  # the field exists

    with tb.group("Search document number 100000005 with 'All Document Types' and select the document"):
        # The number alone is not unique (one document per ledger, company code and year): the app
        # refuses it, so the document is picked from the value help list.
        page.element(css="[id*='AnchorDocument-vhi']", visible=True).click()
        page.element(css="div.sapMDialog", visible=True).verify(True, prop="Visible", timeout=30000)
        f.dialog(DOC_NUMBER_DIALOG).field("Document Number").set(JOURNAL_ENTRY)
        f.dialog(DOC_NUMBER_DIALOG).action("Go").click()
        documents = wait_for_rows(f, f"{DOC_NUMBER_DIALOG}/Items", 2)
        wanted = f"{JOURNAL_ENTRY}/{COMPANY_CODE}/0L/{FISCAL_YEAR}"
        documents.select(documents.find(wanted).row)
        wait_dialog_closed(page)
        assert f.field("Document Number").read() == wanted
        f.go()
        # The G/L document flow shows the journal entry as a box.
        page.element(css="[id*='glDocFlowGraph']", visible=True, index=1).verify(True, prop="Visible", timeout=30000)

    with tb.group("Open the Journal Entry selection: company code, fiscal year, journal entry, Go"):
        f.field("Document Type").set("Journal Entry")
        f.field("Company Code").set(COMPANY_CODE)
        # Second value help icon of the bar is the Journal Entry field (the first is Company Code).
        page.element(css="[id$='-vhi']", visible=True, index=2).click()
        page.element(css="div.sapMDialog", visible=True).verify(True, prop="Visible", timeout=30000)
        page.textbox(css=DIALOG_JE_INPUT).input(JOURNAL_ENTRY)
        f.dialog(JE_DIALOG).action("Go").click()

    with tb.group("The journal entry is listed once per ledger"):
        entries = wait_for_rows(f, f"{JE_DIALOG}/Items", 1)
        assert entries.count() == 4, f"expected one row per ledger (4), got {entries.count()}"
        ledgers = {entries.row(where={"Ledger": ledger}).values["Ledger"] for ledger in ("0L", "0C", "0E", "2L")}
        assert ledgers == {"0L", "0C", "0E", "2L"}

    with tb.group("Select the 0L row and choose Go"):
        entries.select(entries.row(where={"Ledger": "0L"}).number)
        wait_dialog_closed(page)
        f.go()
        page.element(css="[id*='glDocFlowGraph']", visible=True, index=1).verify(True, prop="Visible", timeout=30000)

    with tb.group("Tick Select All and choose 'Display as T-Accounts'"):
        page.element(css="[id^='__group'][id$='glDocFlowGraph-0-checkbox']", visible=True).click(simulated=True)
        f.action("Display as T-Accounts").click()
        wait_for_title(f, "T-Account View")
        f.wait_ready()

    with tb.group("Note the number of entries shown"):
        selected = f.field("Journal Entry").read().split("|")
        entry_count = len(selected)
        print(f"Entries shown in the T-account view: {entry_count}")
        assert entry_count == 4, f"expected the 4 ledger entries of {JOURNAL_ENTRY}, got {selected}"

    with tb.group("The ledgers listed are 0L, 0C, 0E, 2L (M1 and L1 also accepted)"):
        shown = set(f.field("Ledger").read().split("|"))
        assert shown, "no ledger is shown"
        assert shown <= ACCEPTED_LEDGERS, f"unexpected ledgers: {sorted(shown - ACCEPTED_LEDGERS)}"
        assert {"0L", "0C", "0E", "2L"} <= shown, f"missing ledgers: {sorted({'0L','0C','0E','2L'} - shown)}"

    with tb.group("Sign out"):
        sign_out(tb, f)
