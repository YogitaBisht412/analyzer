import socket
import requests
from config import PORTS, TIMEOUT


# Function to scan common ports
def scan_ports(target):

    open_ports = []

    print("\nScanning ports...\n")

    for port in PORTS:

        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:

                s.settimeout(TIMEOUT)

                result = s.connect_ex((target, port))

                if result == 0:
                    print(f"[OPEN] Port {port}")
                    open_ports.append(port)

        except Exception:
            pass

    return open_ports


# Function to check HTTP headers
def check_headers(target):

    findings = []

    try:
        url = "http://" + target

        response = requests.get(url, timeout=5)

        headers = response.headers

        # Check Server header
        if "Server" in headers:
            findings.append(f"Server Header Exposed : {headers['Server']}")
        else:
            findings.append("Server Header Not Found")

        # Check X-Powered-By header
        if "X-Powered-By" in headers:
            findings.append(
                f"X-Powered-By Exposed : {headers['X-Powered-By']}"
            )
        else:
            findings.append("X-Powered-By Header Not Found")

    except Exception:
        findings.append("Unable to retrieve HTTP headers.")

    return findings