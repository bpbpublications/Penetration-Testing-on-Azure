url = "https://snowcapcyber.azurewebsites.net/api/orders"
response = requests.get(url)
print("Status Code:", response.status_code)
print("Response Body:", response.text)
