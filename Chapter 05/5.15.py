import subprocess
# Function to check for available updates on Linux VM
def check_for_updates():
    result = subprocess.run(["sudo", "apt-get", "update"], capture_output=True, text=True)
    return result.stdout
# Function to install updates
def install_updates():
    result = subprocess.run(["sudo", "apt-get", "upgrade", "-y"], capture_output=True, text=True)
    return result.stdout
# Check and install updates
print("Checking for updates...")
print(check_for_updates())
print("Applying updates...")
print(install_updates())
