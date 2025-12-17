from   azure.identity import DefaultAzureCredential
from azure.mgmt.containerregistry import ContainerRegistryManagementClient
def check_acr_permissions(subscription_id, resource_group, registry_name):
    credential = DefaultAzureCredential()
    client = ContainerRegistryManagementClient(credential, subscription_id)
    # Fetch registry permissions
    registry = client.registries.get(resource_group, registry_name)
    if registry.public_network_access != "Disabled":
        print(f"[!] Public network access enabled on registry {registry_name}")
    else:
        print(f"[-] Public network access is disabled on registry {registry_name}"
# Usage
check_acr_permissions("your-subscription-id", "your-resource-group", "your-registry-name")
