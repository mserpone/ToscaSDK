# Enter Vehicle Data tests

Automated tests (Tricentis Automation SDK, pytest) for the requirement in
`requirements/Vehicle Insurance Requirement.md`. Each file covers one acceptance
criterion, so each is one test case in Tosca Cloud.

| Acceptance criterion | File |
|---|---|
| AC1 Page load and step indicator | `test_vehicle_ac01_page_load.py` |
| AC2 Required fields indicated | `test_vehicle_ac02_required_fields.py` |
| AC3 Vehicle Make validation | `test_vehicle_ac03_make.py` |
| AC4 Engine Performance validation | `test_vehicle_ac04_engine_performance.py` |
| AC5 Date of Manufacture validation | `test_vehicle_ac05_date_of_manufacture.py` |
| AC6 Dropdown validation | `test_vehicle_ac06_dropdowns.py` |
| AC7 List Price validation | `test_vehicle_ac07_list_price.py` |
| AC8 License Plate optional | `test_vehicle_ac08_license_plate_optional.py` |
| AC9 Annual Mileage validation | `test_vehicle_ac09_annual_mileage.py` |
| AC10 Next button behavior | `test_vehicle_ac10_next_button.py` |

Out of scope per the requirement: quote calculation, pricing rules, backend integrations.
Shared steps are in `vehicle_form.py`. Locators are unverified against the live app.
