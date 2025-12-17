import os
url = "https://your-azure-webapp-url/login"
data = "username=test&password=test"
command = f"sqlmap -u '{url}' --data='{data}' --batch"
os.system(command)
