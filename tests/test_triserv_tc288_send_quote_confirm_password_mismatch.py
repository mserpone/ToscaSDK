"""TC-288 Send Quote - Confirm Password mismatch

qTest: project 251591 (Tricentis One Testing), TC-288, folder 14418245 (Triserv).

Scenario: Password and Confirm Password must match.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
"""
from triserv_common import (
    field_state, goto_send_quote, is_true, open_vehicle_form, success_dialog_text,
)


def test_send_quote_confirm_password_mismatch(tb):
    """TC-288 Send Quote - Confirm Password mismatch

    Password and Confirm Password must match.
    """
    with tb.group("Complete tabs 1-4 with valid values (select Silver) and click Next to Send Quote"):
        page = open_vehicle_form(tb, "automobile")
        goto_send_quote(page)
    with tb.group("Enter Password Test1234!: value accepted"):
        page.textbox(id="password").input("Test1234!")
        page.textbox(id="search_form").click()
        assert field_state(page, "password") == "valid"
    with tb.group("Enter Confirm Password Test1234?: a mismatch error is shown"):
        page.textbox(id="confirmpassword").input("Test1234?")
        page.textbox(id="search_form").click()
        assert field_state(page, "confirmpassword") == "invalid"
    with tb.group("Click Send: the quote is not sent"):
        page.textbox(id="email").input("john.doe@example.com")
        page.textbox(id="phone").input("8015550100")
        page.textbox(id="username").input("jdoe01")
        if is_true(page, "!document.getElementById('sendemail').disabled"):
            page.button(id="sendemail").click()
        assert "success" not in success_dialog_text(page, timeout=8).lower(), "The quote was sent although the passwords differ"
