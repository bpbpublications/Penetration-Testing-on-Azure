# Retrieve route table associated with a subnet
route_table_id = subnet.route_table.id
route_table_name = route_table_id.split('/')[-1]
route_table = network_client.route_tables.get(resource_group_name, route_table_name)
# Analyze the routes
routes = route_table.routes
for route in routes:
    print(f"Route Name: {route.name}")
    print(f"Address Prefix: {route.address_prefix}")
    print(f"Next Hop Type: {route.next_hop_type}")
    print(f"Next Hop IP: {route.next_hop_ip_address}\n")
    # Check if there are routes directing traffic to untrusted networks
    if route.next_hop_type == "Internet" and route.address_prefix == "0.0.0.0/0":
        print(f"Warning: Route {route.name} allows traffic to the internet for all IPs!\n")
