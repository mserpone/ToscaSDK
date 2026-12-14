"""Write each test's outcome to a results folder, so failures can be analyzed afterwards.

Runs inside whatever starts pytest (including a Tosca Cloud run on a local agent).
One small JSON file is written per test outcome, so parallel runs and Tosca Cloud's
one-file-per-test-case runs never overwrite each other.

Folders tried, in order: $TEST_RESULTS_DIR, C:\\TBOX SDK Tests\\results (Windows), then
%TEMP%\\tosca_results. A marker file _conftest_loaded.json is written at startup, and
write problems are written to _write_errors.log, so a missing result can be traced.

Only the test name, outcome and error message are written: no screenshots, no page
content. Secrets are masked by the SDK, and messages are cut to 3000 characters.
The hook never changes a test's outcome.
"""
import getpass
import json
import os
import re
import sys
import tempfile
import traceback
from datetime import datetime, timezone

import pytest


def _candidates():
    dirs = []
    if os.environ.get("TEST_RESULTS_DIR"):
        dirs.append(os.environ["TEST_RESULTS_DIR"])
    if os.name == "nt":
        dirs.append(r"C:\TBOX SDK Tests\results")
    dirs.append(os.path.join(tempfile.gettempdir(), "tosca_results"))
    return dirs


def _safe(name):
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", name)[:120]


def _write(filename, text):
    """Write into the first folder that works; return the path, or None."""
    errors = []
    for d in _candidates():
        try:
            os.makedirs(d, exist_ok=True)
            path = os.path.join(d, filename)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            return path
        except Exception as e:  # try the next folder
            errors.append(f"{d}: {e!r}")
    try:
        sys.stderr.write("[results-hook] could not write results: " + "; ".join(errors) + "\n")
    except Exception:
        pass
    return None


def pytest_configure(config):
    info = {
        "loaded_at_utc": datetime.now(timezone.utc).isoformat(),
        "cwd": os.getcwd(),
        "rootdir": str(config.rootpath),
        "conftest": __file__,
        "user": getpass.getuser(),
        "python": sys.version.split()[0],
        "args": list(config.invocation_params.args),
        "tried_folders": _candidates(),
    }
    path = _write(f"_conftest_loaded_{os.getpid()}.json", json.dumps(info, indent=2))
    sys.stderr.write(f"[results-hook] loaded; marker: {path}\n")


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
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
                "line": crash.lineno if crash else None,
                "time_utc": stamp.isoformat(),
            }
            name = f"{stamp:%Y%m%dT%H%M%S%fZ}_{_safe(item.nodeid)}_{report.when}.json"
            _write(name, json.dumps(record, indent=2))
    except Exception:
        _write("_write_errors.log", traceback.format_exc())
    return report
