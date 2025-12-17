base_urls = [f"https://instance{i}.example-app-service.azurewebsites.net" for i in range(1, 6)]
for url in base_urls:
try:
response = requests.get(url)
print(f"Instance: {url}, Status Code: {response.status_code}")
except requests.exceptions.RequestException as e:
print(f"Failed to connect to {url}: {e}")
