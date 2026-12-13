# Firewall Audit

Heuristic review of a firewall policy CSV export.

## Status
Early prototype.

## Run
```bash
python main.py policies.csv
```

Expected columns include name (or policy/id), source, destination, service, and action. Export formats differ between vendors; map columns before use. Findings are heuristics, not proof of a vulnerability.
