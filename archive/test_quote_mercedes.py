"""Get an automobile insurance quote for a Mercedes Benz and send it by e-mail."""
from vehicle_flow import run_quote


def test_quote_mercedes(tb):
    run_quote(tb, "Mercedes Benz")
