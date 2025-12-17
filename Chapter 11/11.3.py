import time

def rotate_secret(secret_name):
    """Rotate the secret by changing its value."""
    new_secret_value = "NewSecretValue" + str(time.time())  # Using the current time to create a unique value
    client.set_secret(secret_name, new_secret_value)
    print(f"Secret '{secret_name}' rotated to new value.")

# Rotate the secret every hour (for example)
while True:
    rotate_secret("MySecret")
    time.sleep(3600)  # Rotate every hour
