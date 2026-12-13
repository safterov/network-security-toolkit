"""Static, read-only checks for an exported FortiGate configuration text file."""
import argparse
from pathlib import Path

def analyze(text: str) -> list[str]:
    findings = []
    # First-pass heuristics; this is not a complete FortiOS parser.
    blocks = text.split("config firewall policy")[-1]
    for block in blocks.split("edit ")[1:]:
        policy_id = block.splitlines()[0].strip().strip('"')
        section = block.split("next", 1)[0]
        if "set status disable" in section:
            continue
        if 'set srcaddr "all"' in section or 'set dstaddr "all"' in section:
            findings.append(f"Policy {policy_id}: source or destination is set to all; review scope.")
        if 'set service "ALL"' in section or "set service ALL" in section:
            findings.append(f"Policy {policy_id}: service is ALL; review whether narrower services are possible.")
        if "set action accept" in section and "set logtraffic" not in section:
            findings.append(f"Policy {policy_id}: accept rule has no explicit logtraffic setting in this block.")
    return findings

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path, help="Path to exported configuration text")
    args = parser.parse_args()
    text = args.config.read_text(encoding="utf-8", errors="replace")
    findings = analyze(text)
    print(f"Findings: {len(findings)}")
    for item in findings:
        print(f"- {item}")
    if not findings:
        print("No findings from the current heuristic checks.")

if __name__ == "__main__":
    main()
