import requests
def check_k8s_api_unauthenticated(api_url):
    try:
        response = requests.get(api_url, timeout=3)
        if response.status_code == 200:
            print(f"[!] Kubernetes API is accessible without authentication at {api_url}")
        else:
            print(f"[-] API requires authentication, status code: {response.status_code}")
    except requests.RequestException as e:
        print(f"[-] Could not access API: {e}")

# Usage
check_k8s_api_unauthenticated("http://your-k8s-api-server-url")
