from azure.identity import DefaultAzureCredential
from azure.mgmt.network import NetworkManagementClient
# Set up credentials and client
credential = DefaultAzureCredential()
network_client = NetworkManagementClient(credential, "<subscription_id>")
# Define network security group rule to isolate the VM
security_rule = {
    "name": "Deny_All_Inbound",
    "protocol": "*",
    "source_address_prefix": "*",
    "destination_address_prefix": "*",
    "access": "Deny",
    "direction": "Inbound",
    "priority": 4000,
}
# Apply the security rule to the network security group
network_client.security_rules.create_or_update(
    "<resource_group>",
    "<network_security_group>",
    security_rule["name"],
    security_rule,
)
