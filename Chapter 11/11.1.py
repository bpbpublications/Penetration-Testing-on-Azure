import os
from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient
# Retrieve the Key Vault name from environment variables
key_vault_name = os.environ["KEY_VAULT_NAME"]
KVUri = f"https://{key_vault_name}.vault.azure.net"
# Authenticate using DefaultAzureCredential
credential = DefaultAzureCredential()
client = SecretClient(vault_url=KVUri, credential=credential)
# Set a secret
secret_name = "ExampleSecret"
secret_value = "SecretValue123"
client.set_secret(secret_name, secret_value)
print(f"Secret '{secret_name}' set successfully.")
# Retrieve the secret
retrieved_secret = client.get_secret(secret_name)
print(f"Retrieved secret: {retrieved_secret.value}")
