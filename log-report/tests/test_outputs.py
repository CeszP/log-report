import json
import re
from collections import Counter
from pathlib import Path

def _expected():
    paths, ips, total = Counter(), set(), 0
    with open("/app/access.log") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return total, len(ips), paths.most_common(1)[0][0]


def test_report_exists():
    """Success criterion 1: /app/report.json exists and is valid JSON."""
    assert Path("/app/report.json").exists(), "no report.json found"
    json.loads(Path("/app/report.json").read_text())


def test_total_requests():
    """Success criterion 2: total_requests matches the log line count."""
    expected_total, _, _ = _expected()
    data = json.loads(Path("/app/report.json").read_text())
    assert data["total_requests"] == expected_total


def test_unique_ips():
    """Success criterion 3: unique_ips matches distinct client IPs."""
    _, expected_ips, _ = _expected()
    data = json.loads(Path("/app/report.json").read_text())
    assert data["unique_ips"] == expected_ips


def test_top_path():
    """Success criterion 4: top_path matches the most-requested path."""
    _, _, expected_top = _expected()
    data = json.loads(Path("/app/report.json").read_text())
    assert data["top_path"] == expected_top