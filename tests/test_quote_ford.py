"""Get an automobile insurance quote for a Ford and send it by e-mail."""
from vehicle_flow import run_quote


def test_quote_ford(tb):
    run_quote(tb, "Ford")
