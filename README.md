# Network Security Toolkit

A collection of beginner-friendly, cross-platform network administration and security utilities. This is an early prototype release; validate all results before operational use.

## Projects
- **FortiAudit** — read-only heuristic checks on exported FortiGate configuration text.
- **NetDiscover** — authorized TCP reachability checks for explicitly supplied hosts and ports.
- **Firewall Audit** — review firewall policy CSV exports for broad rules.
- **NetDoc** — turn a CSV inventory into Markdown documentation.
- **LogSentinel** — parse syslog PRI values and summarize severity counts.
- **SubnetMaster** — IPv4 subnet calculations.

## Requirements
Python 3.10 or newer. The initial drafts use only the Python standard library.

## Quick start
Run a tool from the repository root, for example:
`python subnetmaster/main.py 192.168.10.12/24`

Each project folder contains its own README with usage notes.

## Safety and limitations
These are educational prototypes, not production security products. Use network checks only on systems you own or are explicitly authorized to test. Firewall findings are heuristic and require human review. Never commit real firewall configurations, logs, credentials, internal IP inventories, or customer data.

## License
MIT. See [LICENSE](LICENSE).
