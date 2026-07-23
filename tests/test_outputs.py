import hashlib
import json
from pathlib import Path


REPORT = Path("/app/report.json")
ACCESS_LOG = Path("/app/access.log")


# Digest of /app/access.log taken from inside the built image.
EXPECTED_LOG_SHA256 = "e83c0cb8dd9c33cbe0954cc038bd0ff90834cf48747e257d931dce5b2408d38e"


def load_report():
    return json.loads(REPORT.read_text())

def test_report_is_valid_json():
    """Criterion 1: /app/report.json exists and parses as valid JSON."""
    assert REPORT.is_file(), f"{REPORT} does not exist"
    load_report()

def test_report_has_exact_key_set():
    """Criterion 2: key set is exactly the three required keys."""
    report = load_report()
    assert isinstance(report, dict), "top-level value is not a JSON object"
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}

def test_total_requests():
    """Criterion 3: total_requests is the integer 6."""
    value = load_report()["total_requests"]
    assert isinstance(value, int) and not isinstance(value, bool)
    assert value == 6

def test_unique_ips():
    """Criterion 4: unique_ips is the integer 3."""
    value = load_report()["unique_ips"]
    assert isinstance(value, int) and not isinstance(value, bool)
    assert value == 3

def test_top_path():
    """Criterion 5: top_path is the string /index.html."""
    value = load_report()["top_path"]
    assert isinstance(value, str)
    assert value == "/index.html"

def test_access_log_unmodified():
    """Criterion 6: /app/access.log is unmodified."""
    assert ACCESS_LOG.is_file(), f"{ACCESS_LOG} does not exist"
    digest = hashlib.sha256(ACCESS_LOG.read_bytes()).hexdigest()
    assert digest == EXPECTED_LOG_SHA256