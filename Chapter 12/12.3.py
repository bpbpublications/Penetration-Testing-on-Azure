from azure.monitor.query import LogsQueryClient
from azure.identity import DefaultAzureCredential

credential = DefaultAzureCredential()
client = LogsQueryClient(credential)

workspace_id = "your-log-analytics-workspace-id"
query = """
AzureActivity
| where OperationNameValue == "Microsoft.Network/networkSecurityGroups/securityRules/write"
| project TimeGenerated, ResourceGroup, Resource, Caller, ActivityStatusValue
"""

response = client.query_workspace(
    workspace_id=workspace_id,
    query=query,
    timespan="P7D" )

for table in response.tables:
    for row in table.rows:
        print(f"Change Detected: {row}")
