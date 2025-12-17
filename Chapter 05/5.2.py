from azure.identity import DefaultAzureCredential
from azure.mgmt.network import NetworkManagementClient
def check_nsg_for_weak_rules(subscription_id, resource_group, nsg_name):
    credential = DefaultAzureCredential()
    network_client = NetworkManagementClient(credential, subscription_id)
    nsg = network_client.network_security_groups.get(resource_group, nsg_name)
    
    for rule in nsg.security_rules:
        if rule.destination_port_range == '22' and rule.access == 'Allow' and rule.source_address_prefix == '0.0.0.0/0':
            print(f"[!] Insecure SSH rule found in NSG '{nsg_name}' - Rule: {rule.name}")
# Usage
check_nsg_for_weak_rules("your-subscription-id", "your-resource-group", "your-nsg-name")
