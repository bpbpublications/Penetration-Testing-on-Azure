import socket
targets = ["10.0.0.4", "10.0.0.5"]
ports = [22, 80, 443]
for target in targets:
    for port in ports:
        try:
            with socket.create_connection((target, port), timeout=2) as s:
                print(f"Port {port} open on {target}")
        except Exception as e:
            print(f"Port {port} closed on {target}: {str(e)}")
