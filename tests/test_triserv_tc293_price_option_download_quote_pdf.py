"""TC-293 Price Option - Download Quote PDF

qTest: project 251591 (Tricentis One Testing), TC-293, folder 14418245 (Triserv).

Scenario: A PDF of the quote can be downloaded.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
KNOWN DIFFERENCE: the live app has no 'Download Quote' control, so this test ends as an expected failure.
"""
import pytest

from triserv_common import goto_price, is_true, open_vehicle_form


def test_price_option_download_quote_pdf(tb):
    """TC-293 Price Option - Download Quote PDF

    A PDF of the quote can be downloaded.
    """
    with tb.group("Complete tabs 1-3 and select a plan on Select Price Option"):
        page = open_vehicle_form(tb, "automobile")
        goto_price(page)
    with tb.group("Click Download Quote: a PDF file is downloaded"):
        has_control = is_true(
            page, "[...document.querySelectorAll('a,button,input')].some(e=>e.offsetWidth>0 && "
                  "/download.*quote|quote.*pdf/i.test(e.textContent+e.value+e.id+e.title))")
        if not has_control:
            pytest.xfail("Known difference: the app has no 'Download Quote' control on the Select Price "
                         "Option tab (only 'Send Quote' and 'Request Demo' were found), so the PDF "
                         "cannot be downloaded or opened.")
        pytest.fail("A Download Quote control now exists: extend this test to download and open the PDF.")
