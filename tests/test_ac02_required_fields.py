"""AC2 - Required fields are clearly indicated.

All mandatory fields are marked with an asterisk. The label is found as the nearest
label before the field (unverified structure); adjust the xpath if a step fails.
"""
import pytest

from tricentis_automation import V
from vehicle_page import open_vehicle_page

MANDATORY = ["make", "engineperformance", "dateofmanufacture", "numberofseats",
             "fuel", "listprice", "annualmileage"]


@pytest.mark.parametrize("field_id", MANDATORY)
def test_mandatory_field_has_asterisk(tb, field_id):
    page = open_vehicle_page(tb)
    label = page.element(xpath=f"(//*[@id='{field_id}']/preceding::label)[last()]")
    label.verify(V.regex(r".*\*.*"))


def test_optional_license_plate_has_no_asterisk(tb):
    page = open_vehicle_page(tb)
    label = page.element(xpath="(//*[@id='licenseplatenumber']/preceding::label)[last()]")
    assert "*" not in label.read()
