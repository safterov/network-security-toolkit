# NetDiscover

Small authorized TCP reachability checker for explicitly provided IP addresses/hostnames and ports.

## Status
Early prototype.

## Run
```bash
python main.py 192.0.2.10 --ports 22,80,443
```

Only test hosts you own or are explicitly authorized to assess. This checks TCP connection availability; it is not a vulnerability scanner.
