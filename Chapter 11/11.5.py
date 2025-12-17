import os
# Insecure practice: storing secrets in environment variables
secret_value = os.getenv("MY_SECRET")  # Assume secret is exposed in an environment variable
print(f"Retrieved secret: {secret_value}")
