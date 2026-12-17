"""DIAGNOSTIC (delete when done): save a scan of the Fiori launchpad home page to the results folder.

Logs in, scans the home page, and writes what the scan returns to
scan_launchpad_<time>.txt next to the other result files, so locators can be fixed from it.
Needs the same FIORI_USER / FIORI_PASSWORD settings as the Fiori tests. Writes no passwords.
"""
import os
import tempfile
import traceback
from datetime import datetime, timezone

from fiori_common import login


def _results_dir():
    for d in (os.environ.get("TEST_RESULTS_DIR"), r"C:\TBOX SDK Tests\results",
              os.path.join(tempfile.gettempdir(), "tosca_results")):
        if not d:
            continue
        try:
            os.makedirs(d, exist_ok=True)
            return d
        except Exception:
            continue
    return tempfile.gettempdir()


def test_scan_launchpad_home(tb):
    page = login(tb)
    lines = []
    name = f"scan_launchpad_{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}.txt"
    path = os.path.join(_results_dir(), name)

    def snap(label):
        try:
            lines.append(f"### {label}\n{tb.scan()}\n")
        except Exception:
            lines.append(f"### {label} failed\n{traceback.format_exc()}\n")
        with open(path, "w", encoding="utf-8") as f:  # saved after each step, so a later failure keeps these
            f.write("\n".join(lines))

    snap("1 home page")
    page.link(id="sf", tag="A").click()
    snap("2 after clicking Open Search")
    page.textbox(id="searchFieldInShell-input-inner").input("Display Document Flow")
    snap("3 after typing the app name")
    page.link(id="meAreaHeaderButton", tag="A").click()
    snap("4 after clicking Me Area")
