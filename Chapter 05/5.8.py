from kubernetes import client, config
def check_for_privileged_containers():
    # Load Kubernetes configuration
    config.load_kube_config()
    v1 = client.CoreV1Api()
    pods = v1.list_pod_for_all_namespaces(watch=False)
    for pod in pods.items:
        for container in pod.spec.containers:
            if container.security_context and container.security_context.privileged:
                print(f"[!] Privileged container found in pod {pod.metadata.name} in namespace {pod.metadata.namespace}")
# Usage
check_for_privileged_containers()
