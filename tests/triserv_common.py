"""Shared helpers for the Tricentis Vehicle Insurance ("Triserv") tests.

App: https://sampleapp.tricentis.com/101/  (public demo app, no login, no credentials needed).
Locators were found by exploring the live app with `tx`:

* Pages: index.php (vehicle choice, links nav_automobile / nav_truck / nav_motorcycle / nav_camper)
  then app.php with five tabs: entervehicledata, enterinsurantdata, enterproductdata,
  selectpriceoption, sendquote. Each tab header carries a counter (span.counter) with the number
  of required fields still missing; the active header has class idealsteps-step-active.
* A field is valid/invalid when its wrapper div gets the class "valid" / "invalid" (the red error
  text is only drawn while the field has focus), so validation checks read that class.
* Radio buttons and check boxes are hidden; their <label> is clicked.
* Sending the quote shows a SweetAlert dialog (.sweet-alert.visible) with 'Sending e-mail success!'.
"""
import time
from datetime import date, timedelta

import pytest

START_URL = "https://sampleapp.tricentis.com/101/index.php"

TABS = ["entervehicledata", "enterinsurantdata", "enterproductdata", "selectpriceoption", "sendquote"]

# Vehicle data per vehicle type: (field id, kind, value), in the order of the manual tests.
# kind: select = drop-down, text = text box, radio = hidden radio button (label is clicked).
VEHICLES = {
    "automobile": [
        ("make", "select", "BMW"), ("engineperformance", "text", "110"),
        ("dateofmanufacture", "text", "06/15/2020"), ("numberofseats", "select", "5"),
        ("fuel", "select", "Petrol"), ("listprice", "text", "35000"),
        ("licenseplatenumber", "text", "ABC123"), ("annualmileage", "text", "12000"),
    ],
    "truck": [
        ("make", "select", "Volvo"), ("engineperformance", "text", "300"),
        ("dateofmanufacture", "text", "01/10/2019"), ("numberofseats", "select", "3"),
        ("fuel", "select", "Diesel"), ("payload", "text", "800"), ("totalweight", "text", "20000"),
        ("listprice", "text", "90000"), ("licenseplatenumber", "text", "TRK100"),
        ("annualmileage", "text", "40000"),
    ],
    # The motorcycle form has no Fuel Type and no License Plate Number, and its seats list is
    # "numberofseatsmotorcycle" (1 to 3), so those two values of the manual test are not entered.
    "motorcycle": [
        ("make", "select", "Honda"), ("model", "select", "Scooter"), ("cylindercapacity", "text", "125"),
        ("engineperformance", "text", "10"), ("dateofmanufacture", "text", "03/01/2021"),
        ("numberofseatsmotorcycle", "select", "2"), ("listprice", "text", "4000"),
        ("annualmileage", "text", "3000"),
    ],
    "camper": [
        ("make", "select", "Mercedes Benz"), ("engineperformance", "text", "120"),
        ("dateofmanufacture", "text", "05/20/2018"), ("numberofseats", "select", "4"),
        ("righthanddriveno", "radio", None), ("fuel", "select", "Diesel"), ("payload", "text", "600"),
        ("totalweight", "text", "3500"), ("listprice", "text", "60000"),
        ("licenseplatenumber", "text", "CMP42"), ("annualmileage", "text", "15000"),
    ],
}

# Fields of each vehicle type that only that type has (for TC-280).
EXTRA_FIELDS = {
    "automobile": [],
    "truck": ["payload", "totalweight"],
    "motorcycle": ["model", "cylindercapacity"],
    "camper": ["righthanddriveyes", "payload", "totalweight"],
}
ALL_EXTRA_FIELDS = ["payload", "totalweight", "model", "cylindercapacity", "righthanddriveyes"]

PLANS = {"Silver": "selectsilver", "Gold": "selectgold", "Platinum": "selectplatinum",
         "Ultimate": "selectultimate"}

# Valid data used by every flow.
INSURANT = {"first": "John", "last": "Doe", "birth": "04/10/1985", "country": "United States",
            "zip": "84121", "occupation": "Employee"}
SEND = {"email": "john.doe@example.com", "phone": "8015550100", "username": "jdoe01",
        "password": "Test1234!"}


# ---------------------------------------------------------------- dates
def fmt(d):
    """MM/DD/YYYY, the date format of the app."""
    return d.strftime("%m/%d/%Y")


def years_ago(n, from_day=None):
    d = from_day or date.today()
    try:
        return d.replace(year=d.year - n)
    except ValueError:  # 29 February
        return d.replace(year=d.year - n, day=28)


def days_ahead(n):
    return date.today() + timedelta(days=n)


# ---------------------------------------------------------------- low level page helpers
def blur(page):
    """Move focus away from the field (the app validates on blur) without changing anything."""
    page.textbox(id="search_form").click()


def is_true(page, js):
    """page.javascript returns every result as a string, so booleans are compared as text."""
    return page.javascript(f"return !!({js})") == "true"


def wait_until(page, js, timeout=30, message="condition"):
    """Poll a JavaScript expression until it is true."""
    end = time.time() + timeout
    while time.time() < end:
        if is_true(page, js):
            return
        time.sleep(0.3)
    raise AssertionError(f"Timed out after {timeout}s waiting for: {message}")


def click_label(page, input_id):
    """Radio buttons and check boxes are hidden; the label around them is clicked."""
    page.element(css=f"label:has(input#{input_id})").click()


def counter(page, tab):
    """Number of required fields still missing, as shown on the tab header."""
    return int(page.javascript(f"return document.querySelector('#{tab} .counter').textContent"))


def active_tab(page):
    """Name of the active tab (without the counter)."""
    return page.javascript(
        "const a=document.querySelector('.idealsteps-step-active');"
        "return a.textContent.replace(a.querySelector('.counter')?a.querySelector('.counter').textContent:'','').trim()")


def field_state(page, field_id):
    """'valid', 'invalid' or 'untouched' as the app marks the field."""
    return page.javascript(
        f"const c=document.getElementById('{field_id}').closest('.field').className;"
        "return c.includes('invalid')?'invalid':c.includes('valid')?'valid':'untouched'")


def visible(page, field_id):
    return is_true(page, f"(()=>{{const e=document.getElementById('{field_id}');return e&&e.offsetWidth>0}})()")


def set_value(page, field_id, kind, value):
    if kind == "select":
        page.combobox(id=field_id).input(value)
    elif kind == "radio":
        click_label(page, field_id)
    else:
        page.textbox(id=field_id).input(value)


def enter_text(page, field_id, value):
    """Type a value into a text box and leave the field so the app validates it."""
    page.textbox(id=field_id).input(value)
    blur(page)


def check_values(page, field_id, cases):
    """Enter each value and check the app marks it valid/invalid as the test case expects.

    cases: list of (value, expected_valid) or (value, expected_valid, reason). A case with a
    reason is a KNOWN difference between the manual test and the app (found while building the
    test): all other values are still checked, and at the end the test is reported as an expected
    failure (xfail) with that reason. If the app starts to match the manual test again, the test
    fails strictly, which tells you to remove the reason.
    """
    known = []
    for case in cases:
        value, expected_valid = case[0], case[1]
        reason = case[2] if len(case) > 2 else None
        enter_text(page, field_id, value)
        state = field_state(page, field_id)
        ok = state == ("valid" if expected_valid else "invalid")
        if reason:
            if ok:
                raise AssertionError(
                    f"{field_id}={value!r}: the app now behaves as the manual test expects ({state}); "
                    f"remove the known difference: {reason}")
            known.append(f"{field_id}={value!r} is {state}, manual test expects "
                         f"{'valid' if expected_valid else 'invalid'}: {reason}")
        else:
            assert ok, (f"{field_id}={value!r}: expected {'valid' if expected_valid else 'invalid'}, "
                        f"the app shows {state}")
    return known


def report_known(known):
    """Call last in a test: ends it as an expected failure when known differences were seen."""
    if known:
        pytest.xfail("; ".join(known))


# ---------------------------------------------------------------- flows
def open_home(tb):
    tb.open(START_URL)
    page = tb.web.page()
    page.link(id="nav_automobile").verify(True, prop="Visible", timeout=30000)
    return page


def choose_vehicle(page, vehicle):
    page.link(id=f"nav_{vehicle}").click()
    page.combobox(id="make").verify(True, prop="Visible", timeout=30000)


def open_vehicle_form(tb, vehicle="automobile"):
    page = open_home(tb)
    choose_vehicle(page, vehicle)
    return page


def fill_vehicle(page, vehicle="automobile"):
    for field_id, kind, value in VEHICLES[vehicle]:
        set_value(page, field_id, kind, value)


def next_to(page, button_id, first_field_of_next_tab):
    page.button(id=button_id).click()
    page.element(id=first_field_of_next_tab).verify(True, prop="Visible", timeout=30000)


def goto_insurant(page, vehicle="automobile"):
    fill_vehicle(page, vehicle)
    next_to(page, "nextenterinsurantdata", "firstname")


def fill_insurant(page, hobby=True):
    """Valid insurant. The tab counter only reaches 0 once a hobby is ticked, so one is."""
    d = INSURANT
    page.textbox(id="firstname").input(d["first"])
    page.textbox(id="lastname").input(d["last"])
    page.textbox(id="birthdate").input(d["birth"])
    click_label(page, "gendermale")
    page.combobox(id="country").input(d["country"])
    page.textbox(id="zipcode").input(d["zip"])
    page.combobox(id="occupation").input(d["occupation"])
    if hobby:
        click_label(page, "other")


def goto_product(page, vehicle="automobile"):
    goto_insurant(page, vehicle)
    fill_insurant(page)
    next_to(page, "nextenterproductdata", "startdate")


def fill_product(page, optional=True):
    """Valid product data. The counter only reaches 0 once an optional product is ticked."""
    page.textbox(id="startdate").input(fmt(days_ahead(60)))
    page.combobox(id="insurancesum").input("5.000.000,00")
    # Merit Rating and Courtesy Car exist for automobiles only (not truck, motorcycle, camper).
    if visible(page, "meritrating"):
        page.combobox(id="meritrating").input("Bonus 1")
    page.combobox(id="damageinsurance").input("Full Coverage")
    if visible(page, "courtesycar"):
        page.combobox(id="courtesycar").input("Yes")
    if optional:
        click_label(page, "EuroProtection")


def wait_prices(page):
    """The price table is calculated after the tab opens."""
    page.element(css="label:has(input#selectsilver)").verify(True, prop="Visible", timeout=30000)
    wait_until(page, "/\\d/.test((document.getElementById('pricePlans')||{innerText:''}).innerText)",
               timeout=30, message="the price table to show prices")
    time.sleep(1)


def goto_price(page, vehicle="automobile"):
    goto_product(page, vehicle)
    fill_product(page)
    page.button(id="nextselectpriceoption").click()
    wait_prices(page)


def silver_price(page):
    """Price per year of the Silver plan, as a number."""
    text = page.javascript(
        "return [...document.querySelectorAll('#pricePlans tr')].find(r=>/Price per Year/.test(r.innerText))"
        ".innerText")
    # "Price per Year ($)\t104.00\t307.00\t602.00\t1,147.00"
    numbers = [n for n in text.replace(",", "").split() if n.replace(".", "", 1).isdigit()]
    return float(numbers[0])


def choose_plan(page, plan):
    click_label(page, PLANS[plan])
    page.button(id="nextsendquote").click()
    page.element(id="email").verify(True, prop="Visible", timeout=30000)


def goto_send_quote(page, vehicle="automobile", plan="Silver"):
    goto_price(page, vehicle)
    choose_plan(page, plan)


def fill_send_quote(page, password="Test1234!", confirm=None):
    d = SEND
    page.textbox(id="email").input(d["email"])
    page.textbox(id="phone").input(d["phone"])
    page.textbox(id="username").input(d["username"])
    page.textbox(id="password").input(password)
    page.textbox(id="confirmpassword").input(confirm if confirm is not None else password)


def success_dialog_text(page, timeout=60):
    end = time.time() + timeout
    while time.time() < end:
        text = page.javascript(
            "const d=document.querySelector('.sweet-alert.visible');return d?d.innerText.replace(/\\s+/g,' ').trim():''")
        if text:
            return text
        time.sleep(0.5)
    return ""


def send_and_expect_success(page):
    page.button(id="sendemail").click()
    text = success_dialog_text(page)
    assert "Sending e-mail success!" in text, f"No success dialog after Send, dialog text: {text!r}"
    return text


def run_happy_path(tb, vehicle, plan):
    """The end-to-end flow shared by the four 'happy path' tests (TC-278, 289, 295, 301)."""
    with tb.group(f"Open the app and choose {vehicle.title()}"):
        page = open_home(tb)
        assert "Tricentis Vehicle Insurance" in page.javascript("return document.title")
        choose_vehicle(page, vehicle)
        extra = EXTRA_FIELDS[vehicle]
        for field_id in extra:
            assert visible(page, field_id), f"{field_id} is not shown for {vehicle}"
    with tb.group("Enter Vehicle Data"):
        fill_vehicle(page, vehicle)
        assert counter(page, "entervehicledata") == 0, "Vehicle Data counter is not 0"
    with tb.group("Next: Enter Insurant Data"):
        next_to(page, "nextenterinsurantdata", "firstname")
        assert active_tab(page) == "Enter Insurant Data"
    with tb.group("Enter Insurant Data (John Doe, 04/10/1985, Male, United States, 84121, Employee)"):
        fill_insurant(page)
        assert counter(page, "enterinsurantdata") == 0, "Insurant counter is not 0"
        next_to(page, "nextenterproductdata", "startdate")
    with tb.group("Enter Product Data (start date today + 2 months, 5.000.000,00, Bonus 1, Full Coverage, Courtesy Car Yes)"):
        fill_product(page)
        assert counter(page, "enterproductdata") == 0, "Product counter is not 0"
        page.button(id="nextselectpriceoption").click()
        wait_prices(page)
        assert active_tab(page) == "Select Price Option"
    with tb.group(f"Select the {plan} price option and click Next"):
        choose_plan(page, plan)
        assert active_tab(page) == "Send Quote"
    with tb.group("Enter e-mail, phone, username and password, then click Send"):
        fill_send_quote(page)
        assert counter(page, "sendquote") == 0
        send_and_expect_success(page)
    return page


# ---------------------------------------------------------------- more small helpers
def selected_text(page, field_id):
    """Text of the chosen option of a drop-down."""
    return page.javascript(f"const e=document.getElementById('{field_id}');return e.options[e.selectedIndex].text")


def option_texts(page, field_id):
    """Texts of all options of a drop-down, without the '- please select -' entry."""
    raw = page.javascript(
        f"return JSON.stringify([...document.getElementById('{field_id}').options].map(o=>o.text))")
    import json
    return [t for t in json.loads(raw) if "please select" not in t.lower()]


def is_checked(page, field_id):
    return is_true(page, f"document.getElementById('{field_id}').checked")


def click_dialog_ok(page):
    """Confirm the SweetAlert dialog."""
    page.element(css=".sweet-alert.visible button.confirm").click()


def tab_is_green(page, tab):
    """A completed tab (counter 0) gets the class 'zero' on its counter, which the app draws green."""
    return is_true(page, f"document.querySelector('#{tab} .counter').className.includes('zero')")
