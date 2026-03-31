import socket

target = input("Enter target IP or domain: ")

print(f"\nScanning target: {target}")
print("-" * 50)

try:
    for port in range(1, 1025):  # Scan common ports
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(0.5)

        result = s.connect_ex((target, port))

        if result == 0:
            print(f"[+] Port {port} is OPEN")

        s.close()

except KeyboardInterrupt:
    print("\nScan stopped by user")

except socket.gaierror:
    print("Hostname could not be resolved")

except socket.error:
    print("Could not connect to server")