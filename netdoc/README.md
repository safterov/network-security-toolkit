# NetDoc

Generate a Markdown inventory from a CSV file.

## Status
Early prototype.

## Run
```bash
python main.py inventory.csv --output network-inventory.md
```

Recommended CSV fields: hostname, management_ip, vendor, model, location, role, vlan, notes. Do not commit internal IP inventories or sensitive topology details.
