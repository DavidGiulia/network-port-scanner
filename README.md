# Network Port Scanner

A simple TCP port scanner built with Python. The application checks whether selected TCP ports are open on a target IPv4 address using Python's built-in `socket` module.

## Features

- IPv4 address validation
- TCP port scanning
- Port number validation (1–65535)
- Duplicate port removal
- Connection timeout configuration
- Basic error handling
- Organized scan results

## Technologies

- Python
- socket
- ipaddress

## Requirements

- Python 3.10 or newer
- No external dependencies required

## Usage

1. Clone the repository:

   ```bash
   git clone https://github.com/DavidGiulia/network-port-scanner.git
   ```

2. Navigate to the project folder:

   ```bash
   cd Network-Port-Scanner
   ```

3. Run the application:

   ```bash
   python network_port_scanner.py
   ```

The scanner currently checks these default ports:

- 22 – SSH
- 80 – HTTP
- 443 – HTTPS
- 5000 – Common development server port
- 8080 – Alternative HTTP port

## How It Works

The scanner uses TCP sockets to attempt connections to the selected ports.

- A successful connection indicates an open port.
- A failed connection is reported as closed or filtered.
- Connection timeouts and socket errors are handled separately.

## Limitations

- Supports IPv4 addresses only.
- Scans selected TCP ports only.
- Does not currently support UDP scanning.
- Does not identify the services or versions running on open ports.
- A failed connection cannot always distinguish between a closed port and one filtered by a firewall.

## Security Notice

This project is intended for educational purposes. Only scan your own devices or systems for which you have explicit authorization.

## Purpose

This project was developed as part of my Python and networking learning journey, with a focus on understanding TCP connections, ports, and network communication.
