from azure.identity import DefaultAzureCredential
from azure.mgmt.monitor import MonitorManagementClient

credential = DefaultAzureCredential()
subscription_id = 'your-subscription-id'
monitor_client = MonitorManagementClient(credential, subscription_id)

resources = monitor_client.diagnostic_settings.list()
for res in resources:
    print(f"Resource: {res.name} logs to: {res.workspace_id if res.workspace_id else 'Not configured'}")
