"""Get an automobile insurance quote for a Honda and send it by e-mail."""
from vehicle_flow import run_quote


def test_quote_honda(tb):
    run_quote(tb, "Honda")
