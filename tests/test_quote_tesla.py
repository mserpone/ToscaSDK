"""Get an automobile insurance quote for a Tesla and send it by e-mail."""
from vehicle_flow import run_quote


def test_quote_tesla(tb):
    run_quote(tb, "Tesla")
