import socket
services = {
21: "FTP",
22: "SSH",
23: "Telnet",
25: "SMTP",
53: "DNS",
80: "HTTP",
110: "POP3",
139: "NetBIOS",
143: "IMAP",
443: "HTTPS",
3306: "MySQL"
}

print("Simple Python port scanner")
target=input("Enter the target IP address: ")
port_range=input("Enter the port range (e.g., 1-1000): ")

common_ports = [21, 22, 23, 25, 53, 80, 110, 139, 143, 443, 3306]

print("Scanning target:", target)
for ports in common_ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    result = s.connect_ex((target, ports))

    if result == 0:
        if ports in services:
            print("Port", ports, "OPEN -", services[ports])
        else:
            print("Port", ports, "OPEN - Unknown service")
    else:
        print("Port", ports, "closed")

        s.close()