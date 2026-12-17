"""TC-624 Manage Business Partner Master Data (CHANGES DATA).

qTest: project 251591 (Tricentis One Testing), TC-624.

Scenario: in "Manage Business Partner Master Data" the user searches business partner 55555
(Risk BP), opens its object page, goes to the Roles tab, switches to edit mode, creates a role
TR0152 and saves; the role then appears in the Roles list.

This test changes SAP data: it is skipped unless FIORI_ALLOW_DATA_CHANGES=1.

STATUS: PARTLY VERIFIED. Verified live on sapdemo21 (intent BusinessPartner-manage): the list page, its
filters (Business Partner, Role, ...) and the result table "Business Partners". NOT verified: the
object page, the Roles tab, Edit, Create and Save, because business partner 55555 ("Risk BP") does not
exist on this system (Business Partner = 55555 and a search for "Risk" both return "No data found").
The names below come from the pack's object page rules; scan the object page of an existing partner
and adjust them before running with data changes on.
"""
from fiori_common import INTENT_BUSINESS_PARTNER, login, require_data_changes, sign_out

BUSINESS_PARTNER = "55555"
ROLE = "TR0152"


def test_manage_business_partner_add_role(tb):
    """TC-624 Manage Business Partner Master Data

    Open business partner 55555 in Manage Business Partner Master Data, add the role TR0152 on the Roles tab, save and check the role is listed. Changes data.
    """
    require_data_changes()  # skip first: nothing is opened for a run that may not change data

    with tb.group("Log in as the test user"):
        f = login(tb)
        page = tb.web.page()

    with tb.group("Open the app 'Manage Business Partner Master Data'"):
        f.open_app(INTENT_BUSINESS_PARTNER, fresh=True, timeout=120000)
        assert f.page_title() == "Business Partner"

    with tb.group("Search business partner 55555 and open its object page"):
        f.field("Business Partner").set(BUSINESS_PARTNER)
        f.go()
        partners = f.growing_table("Business Partners")
        assert partners.count() == 1, f"business partner {BUSINESS_PARTNER} not found"
        partners.row(where={"Business Partner": BUSINESS_PARTNER}).open()
        f.wait_ready()

    with tb.group("Open the Roles tab and choose Edit"):
        f.section("Roles").open()
        f.action("Edit").click()
        f.wait_ready()

    with tb.group("Create the role TR0152"):
        roles = f.editable_table("Roles")
        roles.add_row({"Business Partner Role": ROLE})

    with tb.group("Save"):
        f.save()

    with tb.group("The role TR0152 appears in the Roles list"):
        f.section("Roles").open()
        roles = f.growing_table("Roles")
        assert roles.find(ROLE), f"role {ROLE} is not listed after saving"

    with tb.group("Sign out"):
        sign_out(tb, f)
