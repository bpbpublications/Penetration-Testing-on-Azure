
from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient
# Initialize the SecretClient with Azure credentials
credential = DefaultAzureCredential()
vault_url = "https://your-keyvault-name.vault.azure.net/"
client = SecretClient(vault_url=vault_url, credential=credential)
# Simulate deletion of a secret while logging is disabled
secret_name = "sensitive-secret"
client.delete_secret(secret_name)
print(f"Secret {secret_name} deleted without logging.")
