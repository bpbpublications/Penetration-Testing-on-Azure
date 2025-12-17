from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient

# Using the DefaultAzureCredential to authenticate (assuming the attacker has sufficient permissions)
credential = DefaultAzureCredential()

# Connecting to the Azure Key Vault
key_vault_name = "my-vault"
KVUri = f"https://{key_vault_name}.vault.azure.net"
client = SecretClient(vault_url=KVUri, credential=credential)

# List all secrets (if the attacker has the necessary permissions)
secrets = client.list_properties_of_secrets()
for secret in secrets:
    print(f"Found secret: {secret.name}")
