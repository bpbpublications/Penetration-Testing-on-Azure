# Retrieve the local network gateway configuration
local_gateway_name = "your_local_network_gateway_name"
local_gateway = network_client.local_network_gateways.get(resource_group_name, local_gateway_name)
# Check the address spaces defined in the local network gateway
print(f"Address Spaces: {local_gateway.local_network_address_space.address_prefixes}\n")
# Validate that address spaces match the expected on-premises networks
expected_address_spaces = ["10.0.0.0/16", "192.168.1.0/24"]
for prefix in local_gateway.local_network_address_space.address_prefixes:
    if prefix not in expected_address_spaces:
        print(f"Warning: Unexpected address space {prefix} found. Ensure correct routing configuration.")
