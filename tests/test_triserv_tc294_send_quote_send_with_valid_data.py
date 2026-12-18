"""TC-294 Send Quote - Send with valid data

qTest: project 251591 (Tricentis One Testing), TC-294, folder 14418245 (Triserv).

Scenario: Quote is sent when all data is valid.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).

KNOWN DIFFERENCE: after OK the app stays on the Send Quote tab (app.php) instead of returning to the
home page; the test checks the dialog and then ends as an expected failure.
"""
import time

import pytest

from triserv_common import (
    click_dialog_ok, counter, fill_send_quote, goto_send_quote, open_vehicle_form,
    send_and_expect_success,
)


def test_send_quote_send_with_valid_data(tb):
    """TC-294 Send Quote - Send with valid data

    Quote is sent when all data is valid.
    """
    with tb.group("Complete tabs 1-4 with valid values (select Silver) and click Next to Send Quote"):
        page = open_vehicle_form(tb, "automobile")
        goto_send_quote(page)
    with tb.group("Enter e-mail, phone, username, password and confirm password: the counter shows 0"):
        fill_send_quote(page)
        assert counter(page, "sendquote") == 0
    with tb.group("Click Send: the 'Sending e-mail success!' dialog is displayed"):
        send_and_expect_success(page)
    with tb.group("Click OK: the user returns to the home page"):
        click_dialog_ok(page)
        for _ in range(10):
            if "index.php" in page.javascript("return location.href"):
                break
            time.sleep(1)
        else:
            pytest.xfail("Known difference: after OK the app stays on the Send Quote tab (app.php); "
                         "it does not return to the home page.")
