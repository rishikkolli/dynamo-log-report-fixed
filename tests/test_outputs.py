import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    return json.loads(REPORT_PATH.read_text())


def test_report_schema():
    """Verifies instruction.md criterion: report.json is a JSON object with exactly total_requests, unique_ips, and top_path."""
    assert REPORT_PATH.exists(), "no report.json found"
    report = load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Verifies instruction.md criterion: total_requests is 6 for the provided access.log."""
    assert load_report()["total_requests"] == 6


def test_unique_ips():
    """Verifies instruction.md criterion: unique_ips is 3 for the provided access.log."""
    assert load_report()["unique_ips"] == 3


def test_top_path():
    """Verifies instruction.md criterion: top_path is /index.html for the provided access.log."""
    assert load_report()["top_path"] == "/index.html"
