import docker
def monitor_container_processes():
    client = docker.from_env()
    containers = client.containers.list()
    suspicious_processes = ["nc", "wget", "curl"]  # Define potentially suspicious processes
    for container in containers:
        exec_output = container.exec_run("ps aux")
        for process in exec_output.output.decode().split("\n"):
            if any(susp_proc in process for susp_proc in suspicious_processes):
                print(f"[!] Suspicious process found in container {container.name}: {process}")
# Usage
monitor_container_processes()
