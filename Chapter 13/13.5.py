from azure.mgmt.compute import ComputeManagementClient
from azure.identity import DefaultAzureCredential
# Authenticate
credential = DefaultAzureCredential()
subscription_id = os.environ["AZURE_SUBSCRIPTION_ID"]
compute_client = ComputeManagementClient(credential, subscription_id)
# Start VM
resource_group = "YourResourceGroup"
vm_name = "YourVMName"
async_vm_start = compute_client.virtual_machines.begin_start(resource_group, vm_name)
async_vm_start.wait()
print(f"VM {vm_name} started.")
