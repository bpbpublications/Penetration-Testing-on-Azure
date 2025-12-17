# Retrieve the ACL settings for the ExpressRoute circuit
for peering in express_route.peerings:
    print(f”Peering Name: {peering.name}”)
    if peering.route_filter:
        print(f”Route Filter: {peering.route_filter.id}”)
    else:
        print(“No route filter applied. This could expose the network to unauthorized traffic.”)
