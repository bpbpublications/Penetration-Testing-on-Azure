import os
from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient
# Retrieve the Key Vault name from environment variables
key_vault_name = os.environ["KEY_VAULT_NAME"]
KVUri = f"https://{key_vault_name}.vault.azure.net"
# Authenticate using DefaultAzureCredential
credential = DefaultAzureCredential()
# Create a SecretClient instance
client = SecretClient(vault_url=KVUri, credential=credential)
# Set a new secret
secret_name = "MySecret"
secret_value = "SuperSecretValue123"
client.set_secret(secret_name, secret_value)
print(f"Secret '{secret_name}' has been set.")
# Retrieve the secret
retrieved_secret = client.get_secret(secret_name)
print(f"Retrieved secret: {retrieved_secret.value}")
