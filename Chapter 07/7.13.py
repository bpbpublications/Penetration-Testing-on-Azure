import requests
def scan_endpoints(base_url, paths):
    for path in paths:
        url = f"{base_url}/{path}"
        try:
            response = requests.get(url)
            print(f"URL: {url}, Status Code: {response.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"Failed to connect to {url}: {e}")
base_url = "https://example-app-service.azurewebsites.net"
paths = ["api/health", "api/internal", "api/admin"]
scan_endpoints(base_url, paths)
