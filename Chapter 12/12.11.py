from azure.mgmt.logic import LogicManagementClient

logic_client = LogicManagementClient(credential, subscription_id)
for app in logic_client.workflows.list_by_subscription():
    print(f"Logic App: {app.name} - Enabled: {app.enabled}")
    triggers = logic_client.workflow_triggers.list('your-resource-group', app.name)
    for trigger in triggers:
        print(f"  Trigger: {trigger.name} - Type: {trigger.properties.workflow_trigger_type}")
