from azure.identity import DefaultAzureCredential
from azure.mgmt.network import NetworkManagementClient
# Azure subscription ID and resource group
subscription_id = "your_subscription_id"
resource_group_name = "your_resource_group_name"
gateway_name = "your_vpn_gateway_name"
# Authenticate with Azure
credential = DefaultAzureCredential()
network_client = NetworkManagementClient(credential, subscription_id)
# Get the VPN Gateway configuration
vpn_gateway = network_client.virtual_network_gateways.get(resource_group_name, gateway_name)
# Extract the VPN settings, including IPsec/IKE policies
for ipsec_policy in vpn_gateway.vpn_client_configuration.vpn_client_ipsec_policies:
    print(f"Encryption Algorithm: {ipsec_policy.ipsec_encryption}")
    print(f"Integrity Algorithm: {ipsec_policy.ipsec_integrity}")
    print(f"DH Group: {ipsec_policy.dh_group}")
    print(f"SA Lifetime: {ipsec_policy.sa_life_time_seconds}")
    print(f"SA Data Size: {ipsec_policy.sa_data_size_kilobytes}\n")
# Check for weak encryption settings
if ipsec_policy.ipsec_encryption not in ["AES256", "AES128"]:
    print("Warning: Weak encryption algorithm detected. Consider upgrading to AES-256.")
if ipsec_policy.dh_group < 14:  # Lower DH groups are considered weak

    print("Warning: Weak Diffie-Hellman group detected. Use DH group 14 or higher for security.")
