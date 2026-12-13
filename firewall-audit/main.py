"""Heuristic review of a firewall policy CSV export."""
import argparse
import csv
from pathlib import Path

def audit(path: Path) -> list[str]:
    findings = []
    with path.open(newline="", encoding="utf-8-sig") as handle:
        for row in csv.DictReader(handle):
            name = row.get("name") or row.get("policy") or row.get("id") or "unnamed rule"
            source = (row.get("source") or row.get("srcaddr") or "").lower()
            destination = (row.get("destination") or row.get("dstaddr") or "").lower()
            service = (row.get("service") or "").lower()
            action = (row.get("action") or "").lower()
            if action in ("accept", "allow", "permit") and (
                source in ("all", "any", "0.0.0.0/0") or destination in ("all", "any", "0.0.0.0/0")
            ):
                findings.append(f"{name}: allow rule has a broad source or destination ({source or '?'} -> {destination or '?'}).")
            if action in ("accept", "allow", "permit") and service in ("all", "any", "*"):
                findings.append(f"{name}: allow rule permits all services; review scope.")
    return findings

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    args = parser.parse_args()
    findings = audit(args.csv_file)
    print(f"Findings: {len(findings)}")
    for finding in findings:
        print("- " + finding)

if __name__ == "__main__":
    main()
