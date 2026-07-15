from scanner import scan_ports, check_headers

target = input("Enter IP or Domain: ")

ports = scan_ports(target)

print("\nOpen Ports")
print(ports)

print("\nSecurity Findings")

for item in check_headers(target):
    print(item)