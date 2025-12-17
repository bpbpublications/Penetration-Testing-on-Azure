import json

swagger_url = "https://snowcapcyber.azure-api.net/swagger/v1/swagger.json"
response = requests.get(swagger_url)

if response.status_code == 200:
    api_spec = json.loads(response.text)
    for path, methods in api_spec['paths'].items():
        for method in methods:
            print(f"Testing {method.upper()} {path}")
else:
    print("Swagger documentation not accessible.")
