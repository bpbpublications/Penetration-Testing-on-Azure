from azure.mgmt.resource import SubscriptionClient

sub_client = SubscriptionClient(credential)
for sub in sub_client.subscriptions.list():
    print(f"Subscription: {sub.display_name} - ID: {sub.subscription_id}")
