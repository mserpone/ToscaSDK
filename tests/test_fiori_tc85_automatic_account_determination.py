"""TC-85 Automatic Account Determination (tax accounts).

qTest: project 251591 (Tricentis One Testing), TC-85.

Scenario: in the wizard "Automatic Account Determination" the user picks the process
Financial Accounting > General Ledger Accounting > Define Tax Accounts (step 1), the transaction
group %TX, transaction key VST and chart of accounts YCOA (step 2), selects all account
assignments (step 3) and reviews them. The review page repeats the area, subarea and process.

Verified live (sapui5-fiori pack, sapdemo21): intent GLAccountDetermination-setupAccountAssignments.
The pack names the step 1 fields (Area, Subarea, Process); the step 2 fields are read-only for the
pack, so they are driven with typed finders on their stable id endings.
"""
from fiori_common import INTENT_ACCOUNT_DETERMINATION, login, sign_out

AREA = "Financial Accounting"
SUBAREA = "General Ledger Accounting"
PROCESS = "Define Tax Accounts"
TRANSACTION_GROUP = "%TX (Tax on Sales/Purchases)"
TRANSACTION_KEY = "VST"
CHART_OF_ACCOUNTS = "YCOA"


def test_automatic_account_determination_tax_accounts(tb):
    """TC-85 Automatic Account Determination

    Walk the Automatic Account Determination wizard for the process Define Tax Accounts (transaction group %TX, key VST, chart YCOA), select all account assignments and review them.
    """
    with tb.group("Log in as the test user"):
        f = login(tb)
        page = tb.web.page()

    with tb.group("Open the app 'Automatic Account Determination'"):
        f.open_app(INTENT_ACCOUNT_DETERMINATION, fresh=True, timeout=120000)
        assert f.page_title() == "Automatic Account Determination"
        f.field("Area").read()

    with tb.group("Step 1: Area, Subarea and Process"):
        f.field("Area").set(AREA)
        f.field("Subarea").set(SUBAREA)
        f.field("Process").set(PROCESS)
        assert f.field("Process").read() == PROCESS
        f.action("Step 2").click()

    with tb.group("Step 2: transaction group %TX, transaction key VST, chart of accounts YCOA"):
        page.combobox(css="[id$='tax.transactiongroup-select']").select(TRANSACTION_GROUP)
        page.textbox(css="input[id$='tax.transactionkey-input-inner']").input(TRANSACTION_KEY, then="TAB")
        page.textbox(css="input[id$='tax.chartofaccount-input-inner']").input(CHART_OF_ACCOUNTS, then="TAB")
        page.textbox(css="input[id$='tax.chartofaccount-input-inner']").verify(CHART_OF_ACCOUNTS, prop="Value")
        f.action("Step 3").click()

    with tb.group("Step 3: select all account assignments"):
        # The table lists the tax codes of transaction key VST; the first row proves it was loaded.
        page.element(text="VST (Input tax)", visible=True, index=1).verify(True, prop="Visible", timeout=60000)
        page.element(css="[id$='-sa']", visible=True).click(simulated=True)
        page.element(text="Items (*", visible=True, index=1).verify(True, prop="Visible")

    with tb.group("Choose Review: the review page shows area, subarea and process"):
        f.action("Review").click()
        for text in (AREA, SUBAREA, PROCESS, TRANSACTION_GROUP, "VST (Input tax)", "YCOA (Standard Chart of Accounts)"):
            page.element(text=text, visible=True, index=1).verify(True, prop="Visible", timeout=30000)

    with tb.group("Sign out"):
        sign_out(tb, f)
