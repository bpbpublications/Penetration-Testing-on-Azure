# Example IP address and port to test
target_ip = "10.1.1.4"  # Internal VNET IP
port = 1433  # Common SQL Server port
try:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(5)
    s.connect((target_ip, port))
    print(f"Connected to {target_ip}:{port}. VNET rules may be misconfigured.")
    s.close()
except socket.error as e:
    print(f"Failed to connect to {target_ip}:{port}: {e}")
