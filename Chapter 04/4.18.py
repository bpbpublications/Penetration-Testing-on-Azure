# Retrieve ExpressRoute circuit information
circuit_name = "your_expressroute_circuit_name"
express_route = network_client.express_route_circuits.get(resource_group_name, circuit_name)
# Check the address prefixes and peering settings
for peering in express_route.peerings:
    print(f"Peering Type: {peering.peering_type}")
    print(f"Primary Peer Address: {peering.primary_peer_address_prefix}")
    print(f"Secondary Peer Address: {peering.secondary_peer_address_prefix}\n")
    # Ensure that routing prefixes match expected settings
    expected_peering_addresses = ["192.168.100.0/24", "10.0.0.0/16"]
    if peering.primary_peer_address_prefix not in expected_peering_addresses:
        print(f"Warning: Unexpected primary peer address {peering.primary_peer_address_prefix} found.")
    if peering.secondary_peer_address_prefix not in expected_peering_addresses:
        print(f"Warning: Unexpected secondary peer address {peering.secondary_peer_address_prefix} found.")
