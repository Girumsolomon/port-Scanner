# Simple Python TCP Port Scanner

A lightweight, single-threaded port scanner written in Python using the standard `socket` and `sys` libraries. This script scans a specified target host for open TCP ports within the full standard range (1-65535).

This tool is designed for network administrators, security enthusiasts, and educational purposes to quickly verify which TCP services are listening on a host.

---

## Features

* **Full TCP Scan:** Scans ports 1 through 65535.
* **DNS Resolution:** Accepts either an IP address or a hostname (automatically translates hostnames to IPv4 addresses).
* **TCP Connect Scan:** Uses the `socket.connect_ex` method, which returns an error code (rather than raising an exception) to determine if a connection can be established.
* **Informative Output:** Prints a banner with the target IP and start time, and lists each open port as it is found.
* **Robust Error Handling:**
    * Gracefully handles user interruption (`Ctrl+C`) with an exit message.
    * Handles hostname resolution failures (`socket.gaierror`).
    * Handles general connection issues (e.g., target host unreachable).

## How It Works

1.  The script accepts a single argument: the target host (IP or hostname).
2.  It uses `socket.gethostbyname()` to resolve hostnames to IPs.
3.  It prints a header banner with timing information.
4.  It initiates a loop through ports 1 to 65534.
5.  For each port, it creates a TCP socket, sets a 1-second timeout, and attempts a connection (`connect_ex`).
6.  If `connect_ex` returns `0` (success), it prints that the port is open.
7.  The socket is immediately closed after each attempt.

## Prerequisites

To run this script, you only need:

* **Python 3.x** installed on your machine.
* The script uses only standard Python libraries (`sys`, `socket`, `datetime`), so no external package installation (`pip`) is required.

## Installation

1.  Clone this repository or download the script file:
    ```bash
    git clone https://github.com/Girumsolomon/port-Scanner.git
    cd Scanner
    ```
2.  Alternatively, simply copy the contents of the image into a file named `scanner.py`.

## Usage

Run the script from your terminal using Python 3, followed by the target IP address or hostname.

**Note on Typo Correction:** The code in the screenshot contains a typo in the syntax suggestion output (line 11 reads `pyhone3`). The correct command is `python3`.

### Syntax

```bash
python3 scanner.py <ip_or_hostname>
