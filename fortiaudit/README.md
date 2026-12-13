# FortiAudit

Static, read-only heuristic checks for an exported FortiGate configuration text file.

## Status
Early prototype; not a complete FortiOS parser.

## Run
```bash
python main.py path/to/sanitized-config.txt
```

Checks currently look for broad source/destination objects, ALL services, and accept policies without an explicit logtraffic line. Syntax variations and nested configuration may affect results. Review every finding manually. Use sanitized sample configs only in public repositories.
