"""Get an automobile insurance quote for a BMW and send it by e-mail."""
from vehicle_flow import run_quote


def test_quote_bmw(tb):
    run_quote(tb, "BMW")
