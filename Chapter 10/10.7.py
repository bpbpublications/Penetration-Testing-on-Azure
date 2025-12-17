headers = {"Content-Type": "application/xml"}
xml_payload = """<?xml version="1.0"?>
<root><username>admin</username><password>password</password></root>"""

response = requests.post("https://snowcapcyber.azurewebsites.net/api/login", data=xml_payload, headers=headers)

print("Status Code:", response.status_code)
print(response.text)
