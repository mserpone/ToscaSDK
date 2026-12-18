"""TC-305 General - Page refresh mid-flow

qTest: project 251591 (Tricentis One Testing), TC-305, folder 14418245 (Triserv).

Scenario: Refreshing partway through is handled cleanly.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
"""
from triserv_common import goto_product, open_vehicle_form


def test_general_page_refresh_mid_flow(tb):
    """TC-305 General - Page refresh mid-flow

    Refreshing partway through is handled cleanly.
    """
    with tb.group("Complete Vehicle and Insurant Data and open Enter Product Data"):
        page = open_vehicle_form(tb, "automobile")
        goto_product(page)
    with tb.group("Press F5 to refresh: the page reloads without errors"):
        page.javascript("location.reload()")
        page = tb.web.page()
        page.link(id="entervehicledata").verify(True, prop="Visible", timeout=30000)
        assert page.javascript("return document.readyState") == "complete"
    with tb.group("Check previously entered tabs: data is either kept or reset consistently"):
        values = page.javascript(
            "return JSON.stringify(['engineperformance','listprice','annualmileage','firstname'].map(id=>{"
            "const e=document.getElementById(id);return e?e.value:null}))")
        import json
        found = [v for v in json.loads(values) if v is not None]
        kept = [v for v in found if v]
        assert len(kept) in (0, len(found)), f"Inconsistent after refresh: {values}"
        print("After F5 the entered data was", "kept" if kept else "reset")
