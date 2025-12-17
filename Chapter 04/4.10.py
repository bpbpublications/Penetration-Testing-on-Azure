# Retrieve ExpressRoute circuit information
circuit_name = “your-expressroute-circuit-name”
express_route = network_client.express_route_circuits.get(resource_group_name, circuit_name)
# Check ExpressRoute properties
print(f”ExpressRoute Circuit Name: {express_route.name}”)
print(f”Provisioning State: {express_route.provisioning_state}”)
print(f”Service Provider: {express_route.service_provider_properties.service_provider_name}”)
print(f”Peering Locations: {express_route.service_provider_properties.peering_location}”)
print(f”Bandwidth (Mbps): {express_route.service_provider_properties.bandwidth_in_mbps}\n”)
# Check for correct routing configuration
for peering in express_route.peerings:
    print(f”Peering Type: {peering.peering_type}”)
    print(f”Primary Peer Address: {peering.primary_peer_address_prefix}”)
    print(f”Secondary Peer Address: {peering.secondary_peer_address_prefix}\n”)
    # Ensure BGP settings are properly configured
    If not peering.is_bgp_enabled:
        print(f”Warning: BGP is not enabled for peering {peering.peering_type}, which could impact routing security!\n”)
