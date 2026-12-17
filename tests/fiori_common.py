"""Shared helpers for the SAP Fiori tests in this folder.

Settings come from environment variables, so no address or credential is stored in the repo:

    FIORI_URL        launchpad address; defaults to the sapdemo21 system below
    FIORI_USER       test user (needs finance / R2R roles)
    FIORI_PASSWORD   password of the test user
    FIORI_CLIENT     optional SAP client, left out when empty
    FIORI_ALLOW_DATA_CHANGES=1
                     needed to run the tests that change data (Reset Cleared Items,
                     Manage Business Partner Master Data); they are skipped otherwise

Locator note: like the vehicle tests, the locators below are written from the manual test
steps and are NOT verified against a live Fiori launchpad. If a step fails with NotFound,
run `tx open <url>` and `tx scan` on that screen and adjust the locator.
"""
import os

import pytest
from tricentis_automation import Secret

DEFAULT_FIORI_URL = (
    "https://sapdemo21.tricentis.com:44301/sap/bc/ui5_ui5/ui2/ushell/shells/abap/FioriLaunchpad.html"
)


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


def login(tb):
    """Open the Fiori launchpad and log in. Returns the page."""
    # Check the settings first, so a missing one skips the test before any browser opens.
    user = setting("FIORI_USER")
    setting("FIORI_PASSWORD")
    tb.open(os.environ.get("FIORI_URL") or DEFAULT_FIORI_URL)
    page = tb.web.page()
    page.textbox(id="USERNAME_FIELD-inner").input(user)
    page.textbox(id="PASSWORD_FIELD-inner").input(Secret.from_env("FIORI_PASSWORD"))
    client = setting("FIORI_CLIENT", required=False)
    if client:
        page.textbox(id="CLIENT_FIELD-inner").input(client)
    page.button(id="LOGIN_LINK").click()
    # The launchpad home page is shown; 'Restore session' pop-up must not stay open.
    page.element(id="shell-header").verify(True, prop="Visible", timeout=60000)
    return page


def open_app(page, app_name):
    """Find an app with the shell search and open it."""
    # The search is behind an icon (scan: link id "sf", aria-label "Open Search"); click it first.
    page.link(id="sf", tag="A").click()
    page.textbox(id="searchFieldInShell-input-inner").input(app_name)
    page.element(text=app_name, visible=True, index=1).click()


def choose_go(page):
    """Click the 'Go' button of the filter bar."""
    page.element(css="button:has-text('Go')", visible=True, index=1).click()


def sign_out(page):
    """Sign out of the launchpad. The browser is closed by the SDK when the test ends."""
    # The user menu is the "Me Area" link (scan: id "meAreaHeaderButton").
    page.link(id="meAreaHeaderButton", tag="A").click()
    page.element(text="Sign Out", visible=True, index=1).click()
    page.element(css="button:has-text('OK')", visible=True, index=1).click()
