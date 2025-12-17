import os
from azure.identity import DefaultAzureCredential
from azure.mgmt.resource import ResourceManagementClient
# Authenticate using DefaultAzureCredential
credential = DefaultAzureCredential()
subscription_id = os.environ["AZURE_SUBSCRIPTION_ID"]
# Initialize Resource Management Client
resource_client = ResourceManagementClient(credential, subscription_id)
# List all resource groups
for rg in resource_client.resource_groups.list():
    print(f"Resource Group: {rg.name}")