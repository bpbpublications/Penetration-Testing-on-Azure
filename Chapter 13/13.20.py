from azure.identity import DefaultAzureCredential
from azure.mgmt.monitor import MonitorManagementClient
# Authenticate using default credentials
credential = DefaultAzureCredential()
subscription_id = 'your-subscription-id'
# Initialize the Monitor Management client
monitor_client = MonitorManagementClient(credential, subscription_id)
# Define the resource ID for the target resource
resource_id = '/subscriptions/your-subscription-id/resourceGroups/your-resource-group/providers/Microsoft.Compute/virtualMachines/your-vm-name'

# Retrieve diagnostic settings for the specified resource
diagnostic_settings = monitor_client.diagnostic_settings.list(resource_id)

# Analyze diagnostic settings
for setting in diagnostic_settings.value:
    print(f'Diagnostic Setting Name: {setting.name}')
    print(f'Logs Enabled: {setting.logs}')
    print(f'Metrics Enabled: {setting.metrics}')
    print('---')
