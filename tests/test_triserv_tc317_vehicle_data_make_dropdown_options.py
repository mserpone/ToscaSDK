"""TC-317 Vehicle Data - Make dropdown options

qTest: project 251591 (Tricentis One Testing), TC-317, folder 14418245 (Triserv).

Scenario: Make dropdown lists all manufacturers.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
"""
from triserv_common import open_vehicle_form, option_texts, selected_text


def test_vehicle_data_make_dropdown_options(tb):
    """TC-317 Vehicle Data - Make dropdown options

    Make dropdown lists all manufacturers.
    """
    with tb.group("Open the app, click Automobile: Enter Vehicle Data is displayed"):
        page = open_vehicle_form(tb, "automobile")
    with tb.group("Open the Make dropdown: all supported makes are listed (Audi ... Volvo)"):
        makes = option_texts(page, "make")
        assert makes[0] == "Audi" and makes[-1] == "Volvo", makes
        assert len(makes) == 15
        assert makes == sorted(makes)
    with tb.group("Select Toyota: Toyota is shown as the selected value"):
        page.combobox(id="make").input("Toyota")
        assert selected_text(page, "make") == "Toyota"
