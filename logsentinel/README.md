# LogSentinel

Basic parser and severity counter for RFC3164-like syslog lines.

## Status
Early prototype.

## Run
```bash
python main.py sample.log
```

This prototype extracts the syslog PRI severity only. It does not yet parse timestamps, hosts, facilities, or detect attacks. Treat log files as sensitive and keep them out of public Git repositories.
