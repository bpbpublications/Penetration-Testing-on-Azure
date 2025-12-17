from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient

# Initialize the SecretClient with Azure credentials
credential = DefaultAzureCredential()
vault_url = "https://your-keyvault-name.vault.azure.net/"
client = SecretClient(vault_url=vault_url, credential=credential)

# List all secrets in the Key Vault
secrets = client.list_properties_of_secrets()

# Loop through each secret and retrieve its value
for secret in secrets:
    secret_value = client.get_secret(secret.name)
    print(f"Secret Name: {secret.name}, Secret Value: {secret_value.value}")
