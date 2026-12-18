"""TC-299 Vehicle Data - Number of Seats range

qTest: project 251591 (Tricentis One Testing), TC-299, folder 14418245 (Triserv).

Scenario: Number of Seats accepts only listed options.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
"""
from triserv_common import field_state, open_vehicle_form, option_texts, selected_text


def test_vehicle_data_number_of_seats_range(tb):
    """TC-299 Vehicle Data - Number of Seats range

    Number of Seats accepts only listed options.
    """
    with tb.group("Open the app, click Automobile: Enter Vehicle Data is displayed"):
        page = open_vehicle_form(tb, "automobile")
        seats = option_texts(page, "numberofseats")
        assert seats[0] == "1" and seats[-1] == "9", seats
    with tb.group("Select the first option in Number of Seats: value accepted"):
        page.combobox(id="numberofseats").input(seats[0])
        assert selected_text(page, "numberofseats") == seats[0]
        assert field_state(page, "numberofseats") != "invalid"
    with tb.group("Select the last option in Number of Seats: value accepted"):
        page.combobox(id="numberofseats").input(seats[-1])
        assert selected_text(page, "numberofseats") == seats[-1]
        assert field_state(page, "numberofseats") != "invalid"
    with tb.group("Free text cannot be typed into the field: it is a drop-down list"):
        assert page.javascript("return document.getElementById('numberofseats').tagName") == "SELECT"
