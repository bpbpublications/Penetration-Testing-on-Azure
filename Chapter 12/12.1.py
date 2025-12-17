from azure.identity import DefaultAzureCredential
from azure.mgmt.network import NetworkManagementClient

credential = DefaultAzureCredential()
subscription_id = 'your-subscription-id'
network_client = NetworkManagementClient(credential, subscription_id)

for nsg in network_client.network_security_groups.list_all(): 
    for rule in nsg.security_rules:
        if rule.access == 'Allow' and rule.direction == 'Inbound':
            if rule.source_address_prefix in ['*', '0.0.0.0/0'] and rule.destination_port_range == '*':
                print(f"Overly permissive rule found in NSG: {nsg.name}, Rule: {rule.name}")
