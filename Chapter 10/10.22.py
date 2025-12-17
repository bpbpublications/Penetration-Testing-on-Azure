import socket

service_names = ["auth-service", "user-service", "payment-service", "admin-console"]
namespace = "default"

for service in service_names:
    try:
        ip = socket.gethostbyname(f"{service}.{namespace}.svc.cluster.local")
        print(f"Service {service} found at {ip}")
    Except socket.gaierror:
        continue
