import requests

bad_payload = {"missing_required_field": True}
response = requests.post('https://api.example.com/resource', json=bad_payload)

print(response.status_code)
print(response.text)
