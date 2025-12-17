from azure.identity import DefaultAzureCredential
from azure.mgmt.network import NetworkManagementClient
# Authenticate to Azure
credential = DefaultAzureCredential()
subscription_id = "your-subscription-id"
network_client = NetworkManagementClient(credential, subscription_id)
# Retrieve NSG associated with a specific subnet
resource_group_name = "your-resource-group"
vnet_name = "your-vnet-name"
subnet_name = "your-subnet-name"
subnet = network_client.subnets.get(resource_group_name, vnet_name, subnet_name)
nsg_id = subnet.network_security_group.id
nsg_name = nsg_id.split('/')[-1]
nsg = network_client.network_security_groups.get(resource_group_name, nsg_name)
# Analyze NSG rules
security_rules = nsg.security_rules
for rule in security_rules:
    print(f"Rule: {rule.name}")
    print(f"Source: {rule.source_address_prefix}")
    print(f"Destination: {rule.destination_address_prefix}")
    print(f"Port Range: {rule.destination_port_range}")
    print(f"Action: {rule.access}")
    print(f"Priority: {rule.priority}\n")
    # Example check for overly permissive rules
    if rule.source_address_prefix == "*" or rule.destination_address_prefix == "*":
        print(f"Warning: Rule {rule.name} is overly permissive!\n")
