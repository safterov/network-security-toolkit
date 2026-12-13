# Safe sample data

Use synthetic, documentation-only data in this repository.

Example firewall CSV header:
```csv
name,source,destination,service,action
Web-Allow,all,192.0.2.10,HTTPS,accept
Admin-SSH,192.0.2.20,192.0.2.10,SSH,accept
```

Example inventory CSV header: `hostname,management_ip,vendor,model,location,role,vlan,notes`.

Use documentation IP ranges (192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24) in public examples.
