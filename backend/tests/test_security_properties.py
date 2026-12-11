from hypothesis import given, settings
from hypothesis import strategies as st

from app.network_baseline import BaselineMonitor


@settings(max_examples=75, deadline=None)
@given(segment=st.text(alphabet=st.characters(whitelist_categories=("Ll", "Nd")), min_size=1, max_size=48))
def test_any_unconfigured_route_is_flagged(segment):
    monitor = BaselineMonitor()
    assert monitor.evaluate("property-test-client", "GET", f"/unmapped/{segment}", 200) == "unexpected_path"


@settings(max_examples=50, deadline=None)
@given(limit=st.integers(min_value=1, max_value=30), extra=st.integers(min_value=1, max_value=8))
def test_rate_threshold_is_consistent(limit, extra):
    monitor = BaselineMonitor({"max_requests_per_minute": limit})
    for _ in range(limit):
        assert monitor.evaluate("property-test-client", "GET", "/health", 200) is None
    for _ in range(extra):
        assert monitor.evaluate("property-test-client", "GET", "/health", 200) == "rate_limit_exceeded"


@settings(max_examples=50, deadline=None)
@given(threshold=st.integers(min_value=1, max_value=10), extra=st.integers(min_value=1, max_value=5))
def test_server_error_threshold_is_consistent(threshold, extra):
    monitor = BaselineMonitor({"max_failed_requests_per_minute": threshold})
    for _ in range(threshold):
        assert monitor.evaluate("property-test-client", "GET", "/health", 500) is None
    for _ in range(extra):
        assert monitor.evaluate("property-test-client", "GET", "/health", 500) == "error_spike"
