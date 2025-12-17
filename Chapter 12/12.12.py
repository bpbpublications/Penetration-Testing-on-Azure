from azure.identity import DefaultAzureCredential
from azure.mgmt.monitor import MonitorManagementClient

credential = DefaultAzureCredential()
subscription_id = 'your-subscription-id'
monitor_client = MonitorManagementClient(credential, subscription_id)

def audit_diagnostic_settings():
    diagnostic_summary = {}
    settings = monitor_client.diagnostic_settings.list()
    for setting in settings:
        resource = setting.id.split('/providers/')[0]
        destinations = {
            'log_analytics': setting.workspace_id,
            'event_hub': setting.event_hub_authorization_rule_id,
            'storage': setting.storage_account_id
        }
        diagnostic_summary[resource] = destinations
    return diagnostic_summary

diag_configurations = audit_diagnostic_settings()
for resource, destinations in diag_configurations.items():
    print(f"Resource: {resource}")
    for dest_type, dest in destinations.items():
        if dest:
            print(f"  {dest_type.title()} -> {dest}")
