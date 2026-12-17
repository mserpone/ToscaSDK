"""TC-94 Display Journal Entries in T-Account View.

qTest: project 251591 (Tricentis One Testing), TC-94.

Scenario: in the app "Display Journal Entries - In T-Account View" the user selects journal entry
100000006 (fiscal year 2023, ledger 0L), runs the search, sees the journal entry's items as T-accounts
(debit and credit side) and switches to the table view.

Verified live (sapui5-fiori pack, sapdemo21): intent AccountingDocument-impact, journal entry token
"100000006/1000/0L/2023", table "Accounting Impact" (debit 200.00 EUR / credit 200.00 EUR on
account 10010000), the "Table" toggle.
DATA NOTE: the manual test names company code 1710. The app derives the company code from the journal
entry, and 100000006 for 2023 exists in company code 1000 on this system, so this test uses 1000.
"""
from fiori_common import INTENT_T_ACCOUNT_VIEW, login, sign_out

COMPANY_CODE = "1000"
FISCAL_YEAR = "2023"
LEDGER = "0L"
JOURNAL_ENTRY = "100000006"
GL_ACCOUNT = "10010000"


def test_display_journal_entries_in_t_account_view(tb):
    """TC-94 Display Journal Entries in T-Account View

    Select journal entry 100000006 (fiscal year 2023, ledger 0L) in the T-account view, check its debit and credit sides and switch to the table view.
    """
    with tb.group("Log in as the test user"):
        f = login(tb)
        page = tb.web.page()

    with tb.group("Open the app 'Display Journal Entries - In T-Account View'"):
        f.open_app(INTENT_T_ACCOUNT_VIEW, fresh=True, timeout=120000)
        assert "T-Account View" in f.page_title()

    with tb.group("Enter journal entry 100000006, company code, fiscal year 2023 and ledger 0L"):
        # The company code, fiscal year and ledger filters are disabled until a journal entry is set;
        # the app suggests them from the entry, so the full entry token carries all four values.
        f.field("Journal Entry").set(f"{JOURNAL_ENTRY}/{COMPANY_CODE}/{LEDGER}/{FISCAL_YEAR}")
        assert f.field("Company Code").read() == COMPANY_CODE
        assert f.field("Fiscal Year").read() == FISCAL_YEAR
        assert f.field("Ledger").read() == LEDGER

    with tb.group("Select all items and choose Go"):
        f.go()
        # The journal entry list on the left shows the one entry, ticked.
        page.element(text="Journal Entries: 1", visible=True, index=1).verify(True, prop="Visible", timeout=30000)
        page.element(text=f"Journal Entry {JOURNAL_ENTRY}", visible=True, index=1).verify(True, prop="Visible")

    with tb.group("The T-account view shows the debit and credit side of the entry"):
        impact = f.virtual_grid("Accounting Impact")
        assert impact.count() == 2
        debit = impact.row(where={"G/L Account": GL_ACCOUNT, "Debit/Credit": "Debit"})
        credit = impact.row(where={"G/L Account": GL_ACCOUNT, "Debit/Credit": "Credit"})
        assert debit.cell("Amount").read() == "200.00 EUR"
        assert credit.cell("Amount").read() == "200.00 EUR"
        assert debit.values["Journal Entry"] == JOURNAL_ENTRY

    with tb.group("Switch to the table view"):
        f.action("Table").click()
        table = f.virtual_grid("Table")
        assert {"Debit", "Credit"} <= set(table.headers())
        assert table.count() >= 2
        # The G/L account column shows "10010000 (Petty Cash)".
        assert table.row(where={"G/L Account": f"{GL_ACCOUNT}*"}).values["Journal Entry"] == JOURNAL_ENTRY

    with tb.group("Sign out"):
        sign_out(tb, f)
