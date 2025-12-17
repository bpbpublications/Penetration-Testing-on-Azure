import requests

fake_data = {
    "name": "Andrew Blyth",
    "ssn": "123-45-6789",
    "credit_card": "4111-1111-1111-1234"
}

response = requests.post('https://api.snowcapcyber.com/register', json=fake_data)
print(f"Status code: {response.status_code}")
