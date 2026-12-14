"""Choose the Silver price option for a Ford automobile insurance quote.

Scenario (Tricentis sample app, https://sampleapp.tricentis.com/101/index.php):
Bob Smith enters vehicle, insurant and product data, then selects the Silver price
option. The test stops at Select Price Option; it does not send the quote.

Locators use the sample app's usual ids and are not verified against the live page.
If a step fails with NotFound, run `tx open <url>` and `tx scan` on that screen.
"""

from datetime import date, timedelta

START_URL = "https://sampleapp.tricentis.com/101/index.php"


def choose(page, input_id):
    """Radio buttons and check boxes on this app are hidden; their label is clicked."""
    page.element(css=f"label:has(input#{input_id})").click()


def test_vehicle_quote_silver(tb):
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
        # The sample app only accepts a start date a while ahead (not in the past, not too
        # close, not too far out). 90 days from today sits in the middle of that window,
        # so the date stays valid whenever the test runs.
        start_date = (date.today() + timedelta(days=90)).strftime("%m/%d/%Y")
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
