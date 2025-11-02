import socket
import sys
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

def scan_port(host, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)  # 1 second timeout
        result = sock.connect_ex((host, port))
        sock.close()
        if result == 0:
            return port
    except:
        return None
    return None

try:
    remoteServer = input("Enter a remote host to scan: ")
    remoteServerIP = socket.gethostbyname(remoteServer)
except socket.gaierror:
    print("Hostname could not be resolved")
    sys.exit()

print("-" * 60)
print(f"Scanning remote host: {remoteServerIP}")
print("-" * 60)

t1 = datetime.now()
open_ports = []

# Use max_workers=100 for controlled concurrency
with ThreadPoolExecutor(max_workers=100) as executor:
    futures = {executor.submit(scan_port, remoteServerIP, port): port for port in range(1, 1025)}
    for future in as_completed(futures):
        port = future.result()
        if port:
            print(f"Port {port}: Open")
            open_ports.append(port)

t2 = datetime.now()
print(f"\nScanning complete in: {t2 - t1}")
print(f"Open ports: {open_ports}")
