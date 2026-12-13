"""Small authorized TCP reachability checker for explicitly provided hosts and ports."""
import argparse
import socket

def check(host: str, ports: list[int], timeout: float) -> None:
    for port in ports:
        try:
            with socket.create_connection((host, port), timeout=timeout):
                print(f"{host}:{port} reachable")
        except OSError:
            print(f"{host}:{port} no connection")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("hosts", nargs="+", help="Explicit authorized hostnames or IPs")
    parser.add_argument("--ports", default="22,80,443", help="Comma-separated TCP ports")
    parser.add_argument("--timeout", type=float, default=1.0)
    args = parser.parse_args()
    try:
        ports = [int(value) for value in args.ports.split(",")]
    except ValueError:
        parser.error("Ports must be comma-separated integers")
    if not ports or any(not 1 <= port <= 65535 for port in ports):
        parser.error("Ports must be 1-65535")
    if args.timeout <= 0:
        parser.error("Timeout must be positive")
    for host in args.hosts:
        check(host, ports, args.timeout)

if __name__ == "__main__":
    main()
