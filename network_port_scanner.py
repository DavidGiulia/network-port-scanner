
import socket
import ipaddress


def validate_target(target):
    try:
        ipaddress.IPv4Address(target)
        return target
    except ipaddress.AddressValueError:
        raise ValueError("Invalid IPv4 address.")


def validate_ports(ports):
    if not isinstance(ports, (list, tuple)) or not ports:
        raise ValueError("Ports must be a non-empty list or tuple.")

    validated_ports = []

    for port in ports:
        if isinstance(port, bool) or not isinstance(port, int):
            raise ValueError(f"Invalid port: {port}. Ports must be integers.")

        if port < 1 or port > 65535:
            raise ValueError(
                f"Port {port} is outside the valid range (1-65535)."
            )

        if port not in validated_ports:
            validated_ports.append(port)

    return validated_ports


def scan_port(target, port, timeout=1):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as scanner:
            scanner.settimeout(timeout)
            result = scanner.connect_ex((target, port))

            if result == 0:
                return "open"
            else:
                return "closed_or_filtered"

    except TimeoutError:
        return "filtered_or_no_response"

    except OSError:
        return "error"


def scan_ports(target, ports):
    results = {}

    for port in ports:
        status = scan_port(target, port)
        results[port] = status

    return results


def display_results(target, results):
    print(f"\nScan results for: {target}")
    print("-" * 35)

    for port, status in results.items():
        print(f"Port {port}: {status}")

    print("-" * 35)


def main():
    target = "127.0.0.1"
    ports = [22, 80, 443, 700000, 8080]

    try:
        target = validate_target(target)
        ports = validate_ports(ports)

        print(f"Scanning target: {target}")

        results = scan_ports(target, ports)
        display_results(target, results)

    except ValueError as error:
        print(f"Input error: {error}")


if __name__ == "__main__":
    main()
