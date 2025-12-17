from kubernetes import client, config
def check_unsafe_capabilities():
    config.load_kube_config()
    v1 = client.CoreV1Api()
    pods = v1.list_pod_for_all_namespaces(watch=False)
    unsafe_capabilities = ["SYS_ADMIN", "NET_ADMIN"]
    for pod in pods.items:
        for container in pod.spec.containers:
            if container.security_context and container.security_context.capabilities:
                for capability in container.security_context.capabilities.add:
                    if capability in unsafe_capabilities:
                        print(f"[!] Container {container.name} in pod {pod.metadata.name} has unsafe capability: {capability}")
# Usage
check_unsafe_capabilities()
