from kubernetes import client, config

config.load_incluster_config()
v1 = client.CoreV1Api()

secrets = v1.list_secret_for_all_namespaces()
for secret in secrets.items:
    print(f"Secret: {secret.metadata.name}")
