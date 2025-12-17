import requests
services = ["service-a", "service-b", "admin-api", "payment-service"]
namespace = "default"

for service in services:
    url = f"http://{service}.{namespace}.svc.cluster.local/admin"
    try:
        response = requests.get(url, timeout=2)
        if response.status_code == 200:
            print(f"Accessible admin endpoint at {url}")
    except requests.exceptions.RequestException:
        continue
