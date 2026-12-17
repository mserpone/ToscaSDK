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
    for label, call in (("tb.scan()", lambda: tb.scan()),
                        ("page.scan()", lambda: page.scan())):
        try:
            lines.append(f"### {label}\n{call()}\n")
        except Exception:
            lines.append(f"### {label} failed\n{traceback.format_exc()}\n")
    name = f"scan_launchpad_{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}.txt"
    with open(os.path.join(_results_dir(), name), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
