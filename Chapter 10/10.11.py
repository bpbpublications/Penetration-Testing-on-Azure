response = requests.get("https://api.example.azure-api.net/swagger/v1/swagger.json")

if response.status_code == 200:
    print("Swagger documentation publicly accessible.")
    print(response.json())
else:
    print("No public Swagger documentation found.")
