"""TC-280 Vehicle Data - Fields per vehicle type

qTest: project 251591 (Tricentis One Testing), TC-280, folder 14418245 (Triserv).

Scenario: Only relevant fields are shown for each vehicle type.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
"""
from triserv_common import ALL_EXTRA_FIELDS, EXTRA_FIELDS, choose_vehicle, open_home, visible


def test_vehicle_data_fields_per_vehicle_type(tb):
    """TC-280 Vehicle Data - Fields per vehicle type

    Only relevant fields are shown for each vehicle type.
    """
    for vehicle in ["automobile", "truck", "motorcycle", "camper"]:
        with tb.group(f"Open the app and click {vehicle.title()}"):
            page = open_home(tb)
            choose_vehicle(page, vehicle)
        with tb.group(f"{vehicle.title()}: only its own fields are shown"):
            expected = EXTRA_FIELDS[vehicle]
            for field_id in ALL_EXTRA_FIELDS:
                assert visible(page, field_id) == (field_id in expected), (
                    f"{vehicle}: field {field_id} should be {'shown' if field_id in expected else 'hidden'}")
