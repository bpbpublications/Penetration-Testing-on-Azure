import requests

# Access VM metadata
metadata_url = "http://169.254.169.254/metadata/instance?api-version=2021-02-01"
headers = {'Metadata': 'true'}
response = requests.get(metadata_url, headers=headers)
if response.status_code == 200:
    print("VM Metadata:")
    print(response.json())
else:
    print("Failed to retrieve metadata.")
