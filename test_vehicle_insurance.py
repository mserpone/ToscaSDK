"""Get an automobile insurance quote on the Tricentis sample app.

Scenario: Bob Smith requests a Silver-priced quote for a 2000 Ford and sends it by e-mail.

Set SAMPLEAPP_PASSWORD in the environment before running (used for both the
Password and Confirm Password fields).

NOTE: locators are based on the sample app's usual ids and have not been
verified against the live page. Run `tx open <url>` and `tx scan` on each screen
to confirm them if a step fails with NotFound.
"""
from datetime import date, timedelta

from tricentis_automation import Secret

START_URL = "https://sampleapp.tricentis.com/101/index.php"


def choose(page, input_id):
    """Radio buttons and check boxes on this app are hidden; their label is clicked."""
    page.element(css=f"label:has(input#{input_id})").click()


def test_vehicle_insurance_quote(tb):
    tb.open(START_URL)
    page = tb.web.page()

    with tb.step("Choose Automobile"):
        page.link(id="nav_automobile").click()
        page.combobox(id="make").verify(True, prop="Visible")

    with tb.step("Enter Vehicle Data"):
        page.combobox(id="make").input("Ford")
        page.textbox(id="engineperformance").input("100")
        page.textbox(id="dateofmanufacture").input("01/01/2000")
        page.combobox(id="numberofseats").input("2")
        page.combobox(id="fuel").input("Gas")
        page.textbox(id="listprice").input("10000")
        page.textbox(id="annualmileage").input("12000")
        page.button(id="nextenterinsurantdata").click()
        page.textbox(id="firstname").verify(True, prop="Visible")

    with tb.step("Enter Insurant Data"):
        page.textbox(id="firstname").input("Bob")
        page.textbox(id="lastname").input("Smith")
        page.textbox(id="birthdate").input("01/01/1995")
        choose(page, "gendermale")
        page.combobox(id="country").input("United States")
        page.textbox(id="zipcode").input("01234")
        page.combobox(id="occupation").input("Employee")
        choose(page, "other")  # Hobbies: Other
        page.button(id="nextenterproductdata").click()
        page.textbox(id="startdate").verify(True, prop="Visible")

    with tb.step("Enter Product Data"):
        # The app rejects start dates in the past or less than a month ahead,
        # so a fixed 01/01/2026 stops working once that date has passed.
        start_date = (date.today() + timedelta(days=60)).strftime("%m/%d/%Y")
        page.textbox(id="startdate").input(start_date)
        page.combobox(id="insurancesum").input("3.000.000,00")
        page.combobox(id="meritrating").input("Super Bonus")
        page.combobox(id="damageinsurance").input("Full Coverage")
        choose(page, "EuroProtection")
        page.combobox(id="courtesycar").input("Yes")
        page.button(id="nextselectpriceoption").click()

    with tb.step("Select Price Option: Silver"):
        silver = page.element(css="label:has(input#selectsilver)")
        silver.verify(True, prop="Visible", timeout=20000)  # prices are still calculating
        silver.click()
        page.button(id="nextsendquote").click()
        page.textbox(id="email").verify(True, prop="Visible")

    with tb.step("Send Quote"):
        page.textbox(id="email").input("bsmith@gmail.com")
        page.textbox(id="username").input("Bsmith")
        page.textbox(id="password").input(Secret.from_env("SAMPLEAPP_PASSWORD"))
        page.textbox(id="confirmpassword").input(Secret.from_env("SAMPLEAPP_PASSWORD"))
        page.button(id="sendemail").click()

    with tb.step("Verify the quote was sent"):
        # The dialog first reads "Not finished yet..." while the e-mail is sent.
        page.element(css=".sweet-alert h2").verify("Sending e-mail success!", timeout=60000)
