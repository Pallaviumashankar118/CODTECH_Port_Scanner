import socket
import sys
from datetime import datetime


def scan_port(target, port):
    """Check whether a specific TCP port is open."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)

    try:
        result = sock.connect_ex((target, port))

        if result == 0:
            try:
                service = socket.getservbyport(port, "tcp")
            except OSError:
                service = "Unknown"

            return True, service

        return False, None

    except socket.error:
        return False, None

    finally:
        sock.close()


def main():
    print("=" * 55)
    print("           CODTECH PORT SCANNER")
    print("=" * 55)

    target = input("Enter target IP or hostname: ").strip()

    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("\nError: Invalid hostname or IP address.")
        sys.exit(1)

    print(f"\nTarget: {target}")
    print(f"IP Address: {target_ip}")

    try:
        start_port = int(input("Enter starting port: "))
        end_port = int(input("Enter ending port: "))

        if not (1 <= start_port <= 65535 and 1 <= end_port <= 65535):
            raise ValueError

        if start_port > end_port:
            raise ValueError

    except ValueError:
        print("\nError: Enter valid ports between 1 and 65535.")
        sys.exit(1)

    print(f"\nScanning ports {start_port}-{end_port}...")
    print("-" * 55)

    start_time = datetime.now()
    open_ports = []

    for port in range(start_port, end_port + 1):
        is_open, service = scan_port(target_ip, port)

        if is_open:
            print(f"[OPEN] Port {port:<5} | Service: {service}")
            open_ports.append(port)

    end_time = datetime.now()

    print("-" * 55)
    print("Scan completed.")
    print(f"Open ports found: {len(open_ports)}")
    print(f"Time taken: {end_time - start_time}")
    print("=" * 55)


if __name__ == "__main__":
    main()