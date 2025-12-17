From azure.cosmos import CosmosClient
endpoint = "https://your-account.documents.azure.com:443/"
key = "your-primary-key"
client = CosmosClient(endpoint, key)
databases = list(client.list_databases())
print(databases)
