from   azure.identity import DefaultAzureCredential
from azure.monitor.query import LogsQueryClient
# Set up credentials and client
credential = DefaultAzureCredential()
logs_client = LogsQueryClient(credential)
# Define a query to detect unusual logins
query = "SigninLogs | where ResultType != 0 | summarize count() by UserPrincipalName, IPAddress"
# Execute the query
response = logs_client.query("<workspace_id>", query)
for row in response.tables[0].rows:
    print(f"User: {row[0]}, IP Address: {row[1]}, Count: {row[2]}")
