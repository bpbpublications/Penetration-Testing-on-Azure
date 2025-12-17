import   subprocess
def scan_container_image(image_name):
    # Run Trivy command to scan container for vulnerabilities
    result = subprocess.run(["trivy", "image", image_name], capture_output=True, text=True)
    print(result.stdout)
# Usage
scan_container_image("myacr.azurecr.io/mycontainerimage:latest")
