from azure.identity import DefaultAzureCredential
from azure.mgmt.network import NetworkManagementClient
# Authenticate to Azure
credential = DefaultAzureCredential()
subscription_id = "your-subscription-id"
network_client = NetworkManagementClient(credential, subscription_id)
# Retrieve NSG rules for a specific Network Security Group
resource_group_name = "your-resource-group"
nsg_name = "your-nsg-name"
nsg = network_client.network_security_groups.get( resource_group_name, nsg_name)
security_rules = nsg.security_rules
# Analyze NSG rules for overly permissive configurations
for rule in security_rules:
    if rule.access == "Allow" and rule.direction == "Inbound":
        print(f"Rule Name: {rule.name}")
        print(f"Source: {rule.source_address_prefix}")
        print(f"Destination: {rule.destination_address_prefix}")
        print(f"Port Range: {rule.destination_port_range}")
        print(f"Action: {rule.access}")
        print(f"Priority: {rule.priority}\n")
        if rule.source_address_prefix == "*" and 
rule.destination_port_range == "*":
            	print(f"Warning: Rule {rule.name} is overly permissive!\n")
