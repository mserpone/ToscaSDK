"""Helpers for the Enter Vehicle Data tests (requirement: Vehicle Insurance Requirement).

The page is the first step of the sample app's 5-step automobile quote process.
These tests check validation only; they never go past the Insurant step or submit a quote.

Locator note: ids are the sample app's usual ids and are not verified against the live
page. Run `tx open <url>` and `tx scan` to confirm one if a step fails with NotFound.
"""
from datetime import date

HOME_URL = "https://sampleapp.tricentis.com/101/index.php"
VEHICLE_URL = "https://sampleapp.tricentis.com/101/app.php"

# A complete, valid set of vehicle data. Override one field to test one rule.
VALID = dict(
    make="Ford", engine="100", dom="01/01/2000", seats="2",
    fuel="Gas", price="10000", mileage="12000", plate=None,
)

MANDATORY_IDS = ["make", "engineperformance", "dateofmanufacture", "numberofseats",
                 "fuel", "listprice", "annualmileage"]


def fmt(d: date) -> str:
    return d.strftime("%m/%d/%Y")


def open_vehicle_page(tb):
    tb.open(VEHICLE_URL)
    page = tb.web.page()
    page.combobox(id="make").verify(True, prop="Visible")
    return page


def fill(page, **overrides):
    """Fill the form with VALID data, replacing the fields given.

    A value of None leaves that field untouched (blank text / default dropdown).
    """
    data = {**VALID, **overrides}
    if data["make"] is not None:
        page.combobox(id="make").input(data["make"])
    if data["engine"] is not None:
        page.textbox(id="engineperformance").input(data["engine"])
    if data["dom"] is not None:
        page.textbox(id="dateofmanufacture").input(data["dom"])
    if data["seats"] is not None:
        page.combobox(id="numberofseats").input(data["seats"])
    if data["fuel"] is not None:
        page.combobox(id="fuel").input(data["fuel"])
    if data["price"] is not None:
        page.textbox(id="listprice").input(data["price"])
    if data["plate"] is not None:
        page.textbox(id="licenseplatenumber").input(data["plate"])
    if data["mileage"] is not None:
        page.textbox(id="annualmileage").input(data["mileage"])


def next_advances(page):
    """Click Next and wait until the Enter Insurant Data step is shown."""
    page.button(id="nextenterinsurantdata").click()
    page.textbox(id="firstname").verify(True, prop="Visible")


def next_blocked(tb, page):
    """Click Next and check that the page stays on Enter Vehicle Data.

    Waits a moment first, so a slow navigation is not mistaken for a block.
    """
    page.button(id="nextenterinsurantdata").click()
    tb.tasks.call("Wait", {"Duration": 1500})
    page.textbox(id="firstname").verify(False, prop="Visible")
    page.combobox(id="make").verify(True, prop="Visible")
