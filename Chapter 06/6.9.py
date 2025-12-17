import re
def scan_for_storage_keys(file_path):
    key_pattern = r"[A-Za-z0-9+/=]{88}"  # Pattern for base64-encoded storage keys
    Try:
        with open(file_path, 'r') as file:
            content = file.read()
            matches = re.find all(key_pattern, content)
            If matches:
                print(f"Potential Storage Keys Found: {matches}")
            Else:
                print("No storage keys found.")
    Except Exception as e:
        print(f"Error scanning file: {e}")
# Scan a sample configuration file
scan_for_storage_keys("example_config.txt")
