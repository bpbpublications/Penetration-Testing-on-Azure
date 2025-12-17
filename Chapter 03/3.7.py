# import the libraries required
import requests
# Define the proxies that we are going to use
proxies = {
    'http': 'http://us-proxy.example.com:8080',
    'https': 'https://us-proxy.example.com:8080',
}
# Define URL for authentication in Microsoft Azure
url = "https://login.microsoftonline.com"
# Send a request to Azure AD login page through a US-based proxy server
response = requests.get(url, proxies=proxies)
# Check if the response is successful 
if response.status_code == 200:
    print("Access granted via US proxy!")
else:
    print("Access denied.")
