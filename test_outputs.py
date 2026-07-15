import json
from pathlib import Path

REPORT = Path("/app/report.json")


def test_report_exists():
    """Success Criterion 1: Create /app/report.json."""
    assert REPORT.exists()


def test_report_is_valid_json():
    """Success Criterion 2: report.json contains valid JSON."""
    with REPORT.open() as f:
        json.load(f)


def test_report_schema():
    """Success Criterion 3: report.json contains the required fields."""
    with REPORT.open() as f:
        report = json.load(f)

    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_report_values():
    """Success Criterion 4: report.json contains the correct values."""
    with REPORT.open() as f:
        report = json.load(f)

    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3
    assert report["top_path"] == "/index.html"