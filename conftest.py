"""Write each test's outcome to a results folder, so failures can be analyzed afterwards.

Runs inside whatever starts pytest (including a Tosca Cloud run on a local agent).
One small JSON file is written per test and phase outcome, so parallel runs and
Tosca Cloud's one-file-per-test-case runs never overwrite each other.

Folder: $TEST_RESULTS_DIR if set, else C:\\TBOX SDK Tests\\results on Windows.
Only the test name, outcome and error message are written: no screenshots, no page
content. Secrets are masked by the SDK, and the message is cut to 3000 characters.
If the folder cannot be written, the tests are not affected.
"""
import json
import os
import re
from datetime import datetime, timezone

import pytest

DEFAULT_DIR = r"C:\TBOX SDK Tests\results" if os.name == "nt" else None
RESULTS_DIR = os.environ.get("TEST_RESULTS_DIR", DEFAULT_DIR)


def _safe(name):
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", name)[:120]


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    if not RESULTS_DIR:
        return report
    try:
        # Record failures in any phase, and the outcome of each test's call phase.
        if report.failed or report.when == "call":
            crash = getattr(report.longrepr, "reprcrash", None)
            message = crash.message if crash else (str(report.longrepr) if report.failed else None)
            stamp = datetime.now(timezone.utc)
            record = {
                "test": item.nodeid,
                "phase": report.when,
                "outcome": report.outcome,
                "message": message[:3000] if message else None,
                "file": str(item.fspath.basename) if hasattr(item, "fspath") else None,
                "line": crash.lineno if crash else None,
                "time_utc": stamp.isoformat(),
            }
            os.makedirs(RESULTS_DIR, exist_ok=True)
            name = f"{stamp:%Y%m%dT%H%M%S%fZ}_{_safe(item.nodeid)}_{report.when}.json"
            with open(os.path.join(RESULTS_DIR, name), "w", encoding="utf-8") as f:
                json.dump(record, f, indent=2)
    except Exception:
        pass  # never let result writing break a test
    return report
