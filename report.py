# report.py

from datetime import datetime
import os
from config import REPORT_FILE


def generate_report(target, open_ports, findings):

    # Create reports folder if it doesn't exist
    os.makedirs("reports", exist_ok=True)

    with open(REPORT_FILE, "w") as file:

        file.write("=" * 40 + "\n")
        file.write(" MINI VULNERABILITY SCANNER REPORT\n")
        file.write("=" * 40 + "\n\n")

        file.write(f"Target : {target}\n")
        file.write(f"Date   : {datetime.now()}\n\n")

        file.write("Open Ports\n")
        file.write("-" * 20 + "\n")

        if open_ports:
            for port in open_ports:
                file.write(f"Port {port}\n")
        else:
            file.write("No Open Ports Found\n")

        file.write("\nSecurity Findings\n")
        file.write("-" * 20 + "\n")

        for finding in findings:
            file.write(f"- {finding}\n")

        file.write("\nScan Completed Successfully\n")

    return REPORT_FILE