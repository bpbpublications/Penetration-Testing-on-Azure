key = "your-primary-key"
client = CosmosClient(endpoint, key)
databases = client.list_databases()
for db in databases:
    print(f"Database: {db['id']}")
    containers = client.get_database_client(db['id']).list_containers()
    for a container in containers:
        print(f"  Container: {container['id']}")
