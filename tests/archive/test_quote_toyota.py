"""Get an automobile insurance quote for a Toyota and send it by e-mail."""
from vehicle_flow import run_quote


def test_quote_toyota(tb):
    run_quote(tb, "Toyota")
