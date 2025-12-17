import socket
import requests

def scan_vm_for_vulnerable_services(ip_address, port):
    # Check if the port is open
    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
        if s.connect_ex((ip_address, port)) == 0:
            try:
                # Send an HTTP request to identify the server
                response = requests.get(f'http://{ip_address}:{port}', timeout=3)
                server_header = response.headers.get('Server', 'Unknown')
                print(f"[+] Port {port} is open - Server: {server_header}")
                
                # Check for specific vulnerable versions
                if 'Apache/2.4.49' in server_header:
                    print("[!] Vulnerable Apache detected!")
            except requests.RequestException as e:
                print(f"[-] Could not connect to port {port}: {e}")

# Usage
scan_vm_for_vulnerable_services("192.168.1.10", 80)
