# SubnetMaster

IPv4 network, broadcast, host range and capacity calculator.

## Status
Early prototype.

## Run
```bash
python main.py 192.168.10.12/24
```

Uses Python's standard-library ipaddress module. The usable-host count is a traditional IPv4 estimate; /31 and /32 networks have special use cases.
