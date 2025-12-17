# Retrieve VNet peering information
vnet = network_client.virtual_networks.get(resource_group_name, vnet_name)
vnet_peerings = vnet.virtual_network_peerings
for peering in vnet_peerings:
    print(f"Peering Name: {peering.name}")
    print(f"Remote VNet: {peering.remote_virtual_network.id}")
    print(f"Peering State: {peering.peering_state}")
    print(f"Allow Forwarded Traffic: {peering.allow_forwarded_traffic}")
    print(f"Allow Gateway Transit: {peering.allow_gateway_transit}")
    print(f"Use Remote Gateways: {peering.use_remote_gateways}\n")
    # Check if forwarded traffic is allowed (potential security risk)
    if peering.allow_forwarded_traffic:
        print(f"Warning: Peering {peering.name} allows forwarded traffic, which could enable unauthorized access!\n")
