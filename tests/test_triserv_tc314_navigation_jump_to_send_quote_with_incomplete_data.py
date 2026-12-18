"""TC-314 Navigation - Jump to Send Quote with incomplete data

qTest: project 251591 (Tricentis One Testing), TC-314, folder 14418245 (Triserv).

Scenario: Quote cannot be sent when earlier tabs are incomplete.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
"""
from triserv_common import (
    active_tab, counter, fill_send_quote, is_true, open_vehicle_form, success_dialog_text, visible,
)


def test_navigation_jump_to_send_quote_with_incomplete_data(tb):
    """TC-314 Navigation - Jump to Send Quote with incomplete data

    Quote cannot be sent when earlier tabs are incomplete.
    """
    with tb.group("Open Automobile and click the Send Quote tab header directly: Vehicle Data still shows missing fields"):
        page = open_vehicle_form(tb, "automobile")
        page.link(id="sendquote").click()
        assert active_tab(page) == "Send Quote"
        assert counter(page, "entervehicledata") > 0
    with tb.group("Fill Send Quote with valid values and click Send: the quote is not sent"):
        # With the earlier tabs incomplete the app does not show the Send Quote form at all, so there
        # is nothing to fill and the quote cannot be sent. If it is shown, sending must still fail.
        if visible(page, "email"):
            fill_send_quote(page)
            if is_true(page, "!document.getElementById('sendemail').disabled"):
                page.button(id="sendemail").click()
            assert "success" not in success_dialog_text(page, timeout=8).lower(), (
                "The quote was sent although earlier tabs are incomplete")
        else:
            assert "success" not in success_dialog_text(page, timeout=1).lower()
