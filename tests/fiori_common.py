"""Shared helpers for the SAP Fiori tests in this folder (SDK 0.5.x, SAP Fiori technology pack).

Settings come from environment variables (in Tosca Cloud: playlist parameters), so no address or
credential is stored in the repo:

    FIORI_URL        launchpad address; defaults to the sapdemo21 system below
    FIORI_USER       test user (needs finance / R2R roles)
    FIORI_PASSWORD   password of the test user (read through Secret, never printed)
    FIORI_CLIENT     optional SAP client, added to the launchpad URL when set
    FIORI_ALLOW_DATA_CHANGES=1
                     needed to run the tests that change data (Reset Cleared Items,
                     Manage Business Partner Master Data); they are skipped otherwise

Locators were taken from live scans of the launchpad with `tx` (see each test's docstring for
what was verified). Apps are opened by their semantic intent, the shell search is not needed.
"""
import os
import time

import pytest
from tricentis_automation import Secret
from tricentis_automation.fiori import Fiori

# The Fiori pack is experimental: Fiori(tb) needs it switched on in the test's process.
os.environ.setdefault("TX_EXPERIMENTAL", "on")

DEFAULT_FIORI_URL = (
    "https://sapdemo21.tricentis.com:44301/sap/bc/ui5_ui5/ui2/ushell/shells/abap/FioriLaunchpad.html"
)

# Intents of the apps, read from the launchpad's address after opening each app.
INTENT_DOCUMENT_FLOW = "AccountingDocument-flowDisplay"
INTENT_T_ACCOUNT_VIEW = "AccountingDocument-impact"
INTENT_ACCOUNT_DETERMINATION = "GLAccountDetermination-setupAccountAssignments"
INTENT_GL_OVERVIEW = "GeneralLedgerOverview-display"
INTENT_CHART_OF_ACCOUNTS = "ChartOfAccounts-manage"
INTENT_RESET_CLEARED_ITEMS = "ClearingAccountingDocument-resetClearedItems"
INTENT_BUSINESS_PARTNER = "BusinessPartner-manage"


def setting(name, required=True):
    value = os.environ.get(name, "")
    if required and not value:
        # Fail, not skip: a skipped test can show as passed in a run report.
        pytest.fail(f"Environment variable {name} is not set for this run", pytrace=False)
    return value


def require_data_changes():
    """Skip a test that changes data in the system unless the run allows it."""
    if os.environ.get("FIORI_ALLOW_DATA_CHANGES") != "1":
        pytest.skip("Test changes data; set FIORI_ALLOW_DATA_CHANGES=1 to run it")


def launchpad_url():
    url = os.environ.get("FIORI_URL") or DEFAULT_FIORI_URL
    client = setting("FIORI_CLIENT", required=False)
    if client and "sap-client=" not in url:
        url += ("&" if "?" in url else "?") + f"sap-client={client}"
    return url


def login(tb):
    """Check the settings, open the launchpad and log in. Returns the Fiori helper."""
    # Check the settings first, so a missing one fails the test before any browser opens.
    user = setting("FIORI_USER")
    setting("FIORI_PASSWORD")
    f = Fiori(tb)
    f.login(launchpad_url(), user, Secret.from_env("FIORI_PASSWORD"))
    return f


def sign_out(tb, f):
    """Sign out through the user menu (Me Area) and check that the login page is shown again."""
    page = tb.web.page()
    f.action("Me Area").click()
    page.element(text="Sign Out", visible=True, index=1).click()
    page.element(css="div.sapMDialog button", text="OK", visible=True, index=1).click()
    # The page is replaced by the login page: ask for a fresh page handle until it shows the user field.
    deadline = time.time() + 60
    while True:
        try:
            tb.web.page().textbox(id="USERNAME_FIELD-inner").verify(True, prop="Visible", timeout=5000)
            return
        except Exception:
            if time.time() > deadline:
                raise
            time.sleep(1)


def wait_for_rows(f, name, minimum, timeout=30):
    """Return the virtual grid `name` once it lists at least `minimum` rows.

    A value help table is only found by name after its search ran, and fills a moment after Go.
    """
    deadline = time.time() + timeout
    last = None
    while time.time() < deadline:
        try:
            table = f.virtual_grid(name)
            if table.count() >= minimum:
                return table
        except Exception as error:  # not on the page yet
            last = error
        time.sleep(1)
    raise AssertionError(f"table {name!r} did not list {minimum} row(s) within {timeout}s ({last})")


def wait_dialog_closed(page, timeout=30):
    """Wait until no UI5 dialog is open (selecting a row of a value help closes it a moment later)."""
    deadline = time.time() + timeout
    while time.time() < deadline:
        if str(page.javascript("return !Array.from(document.querySelectorAll('.sapMDialog')).some(d => d.getBoundingClientRect().width > 0)")).lower() == "true":
            return
        time.sleep(0.5)
    raise AssertionError("a dialog is still open")


def wait_for_count_at_most(table, maximum, timeout=30):
    """Wait until a filtered result table has been narrowed down to at most `maximum` rows."""
    deadline = time.time() + timeout
    count = table.count()
    while count > maximum and time.time() < deadline:
        time.sleep(1)
        count = table.count()
    return count


def wait_for_title(f, text, timeout=60):
    """Wait until the browser title contains `text` (an app opened by a click changes it a moment later)."""
    deadline = time.time() + timeout
    title = f.page_title()
    while text not in title and time.time() < deadline:
        time.sleep(1)
        title = f.page_title()
    assert text in title, f"page title is {title!r}, expected it to contain {text!r}"
