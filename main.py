from scanner import scan_ports, check_headers
from report import generate_report
def main():
    print("=" * 45)
    print("   MINI VULNERABILITY SCANNER")
    print("=" * 45)

    target = input("\nEnter IP Address or Domain: ")

    # Scan ports
    open_ports = scan_ports(target)

    print("\nChecking HTTP Headers...\n")

    findings = check_headers(target)

    print("\nSecurity Findings")
    print("-" * 25)
    for item in findings:
        print(item)
    report = generate_report(
        target,
        open_ports,
        findings
    )
    print("\n--------------------------------")
    print("Scan Completed Successfully")
    print(f"Report Saved: {report}")
    print("--------------------------------")


if __name__ == "__main__":
    main()