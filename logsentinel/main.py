"""Basic parser and severity counter for RFC3164-like syslog lines."""
import argparse
import re
from collections import Counter
from pathlib import Path

PATTERN = re.compile(r"<(?P<pri>\d{1,3})>")

def summarize(path: Path):
    counts = Counter()
    total = 0
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        total += 1
        match = PATTERN.search(line)
        if match:
            priority = int(match.group("pri"))
            counts[priority % 8] += 1
        else:
            counts["unparsed"] += 1
    return total, counts

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("logfile", type=Path)
    args = parser.parse_args()
    total, counts = summarize(args.logfile)
    print(f"Total lines: {total}")
    for severity, number in sorted((key, value) for key, value in counts.items() if isinstance(key, int)):
        print(f"Severity {severity}: {number}")
    if counts["unparsed"]:
        print(f"Unparsed: {counts['unparsed']}")

if __name__ == "__main__":
    main()
