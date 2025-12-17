import socket
def check_port(ip, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1)  # Timeout in seconds
            s.connect((ip, port))
            print(f"Port {port} on {ip} is open.")
    except (socket.timeout, ConnectionRefusedError):
        print(f"Port {port} on {ip} is closed.")
database_ip = "192.168.1.10"
database_ports = [3306, 1433, 5432]  # MySQL, SQL Server, PostgreSQL
for port in database_ports:
    check_port(database_ip, port)
