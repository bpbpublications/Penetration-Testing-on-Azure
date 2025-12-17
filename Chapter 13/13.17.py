from azure.identity import DefaultAzureCredential
from azure.mgmt.monitor import MonitorManagementClient
from datetime import datetime, timedelta
# Authenticate using default credentials
credential = DefaultAzureCredential()
subscription_id = 'your-subscription-id'
# Initialize the Monitor Management client
monitor_client = MonitorManagementClient(credential, subscription_id)
# Define the time range for activity logs
start_time = datetime.utcnow() - timedelta(days=1)
end_time = datetime.utcnow()
# Retrieve activity logs within the specified time range
activity_logs = monitor_client.activity_logs.list(
    filter=f"eventTimestamp ge '{start_time.isoformat()}Z' and eventTimestamp le '{end_time.isoformat()}Z'"
)
# Analyze activity logs
for log in activity_logs:
    print(f'Time: {log.event_timestamp}')
    print(f'Operation: {log.operation_name.value}')
    print(f'Caller: {log.caller}')
    print('---')
