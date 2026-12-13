"""IPv4 network, broadcast, host range and capacity calculator."""
import argparse
import ipaddress

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("network", help="IPv4 address or network, e.g. 192.168.10.12/24")
    args = parser.parse_args()
    try:
        network = ipaddress.ip_network(args.network, strict=False)
    except ValueError as error:
        parser.error(str(error))
    if network.version != 4:
        parser.error("This first draft supports IPv4 only")
    print(f"Network: {network.network_address}/{network.prefixlen}")
    print(f"Netmask: {network.netmask}")
    print(f"Wildcard: {network.hostmask}")
    print(f"Broadcast: {network.broadcast_address}")
    print(f"Total addresses: {network.num_addresses}")
    usable = network.num_addresses if network.prefixlen >= 31 else max(network.num_addresses - 2, 0)
    print(f"Usable hosts: {usable}")
    if network.prefixlen < 31:
        print(f"Host range: {network.network_address + 1} - {network.broadcast_address - 1}")

if __name__ == "__main__":
    main()
