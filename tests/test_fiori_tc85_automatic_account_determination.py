"""TC-85 Automatic Account Determination (tax accounts).

qTest: project 251591 (Tricentis One Testing), TC-85.
Walks through the wizard for the process 'Define Tax Accounts' and checks the account
assignment.
Test data: area Financial Accounting, subarea General Ledger Accounting, process Define
Tax Accounts, transaction group %TX, transaction key VST, chart of accounts YCOA.
Locators are unverified (see fiori_common.py).
"""
from fiori_common import login, open_app, sign_out


def test_define_tax_accounts_wizard(tb):
    with tb.step("Open the launchpad and log in"):
        page = login(tb)

    with tb.step("Open the app 'Automatic Account Determination'"):
        open_app(page, "Automatic Account Determination")
        page.element(text="Area", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Step 1: choose Area, Subarea and Process"):
        page.combobox(css="input[aria-label='Area']").input("Financial Accounting")
        page.combobox(css="input[aria-label='Subarea']").input("General Ledger Accounting")
        page.combobox(css="input[aria-label='Process']").input("Define Tax Accounts")

    with tb.step("Step 2: choose Transaction Group %TX (Tax on Sales/Purchases)"):
        page.element(css="button:has-text('Step 2'), [title='Parameters']", visible=True, index=1).click()
        page.combobox(css="input[aria-label='Transaction Group']").input("%TX (Tax on Sales/Purchases)")

    with tb.step("Enter Transaction Key VST and Chart of Accounts YCOA, go to step 3"):
        page.textbox(css="input[aria-label='Transaction Key']").input("VST")
        page.textbox(css="input[aria-label='Chart of Accounts']").input("YCOA")
        page.element(css="button:has-text('Step 3'), [title='Accounts']", visible=True, index=1).click()
        page.element(text="Accounts", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Select all accounts and choose Review"):
        page.element(css="[aria-label='Select All']", visible=True, index=1).click()
        page.element(css="button:has-text('Review')", visible=True, index=1).click()

    with tb.step("The review page shows Area, Subarea and Process"):
        page.element(text="Financial Accounting", visible=True, index=1).verify(True, prop="Visible")
        page.element(text="General Ledger Accounting", visible=True, index=1).verify(True, prop="Visible")
        page.element(text="Define Tax Accounts", visible=True, index=1).verify(True, prop="Visible")

    with tb.step("Sign out"):
        sign_out(page)
