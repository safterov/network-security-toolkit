"""Generate a Markdown inventory from a CSV file."""
import argparse
import csv
from pathlib import Path

def generate(source: Path, output: Path) -> int:
    with source.open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))
    lines = ["# Network Inventory", "", f"Assets documented: {len(rows)}", ""]
    for row in rows:
        title = row.get("hostname") or row.get("name") or "Unnamed asset"
        lines.append(f"## {title}")
        for key, value in row.items():
            if value:
                lines.append(f"- **{key}:** {value}")
        lines.append("")
    output.write_text("\n".join(lines), encoding="utf-8")
    return len(rows)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("-o", "--output", type=Path, default=Path("network-inventory.md"))
    args = parser.parse_args()
    print(f"Documented {generate(args.inventory, args.output)} assets in {args.output}")

if __name__ == "__main__":
    main()
