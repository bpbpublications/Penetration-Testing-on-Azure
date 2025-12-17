import re
def scan_for_sas_tokens(file_path):
    sas_pattern = r"https://.*?(\?.*?sig=.*?)(?=\s|$)"
    try:
        with open(file_path, 'r') as file:
            content = file.read()
            matches = re.find all(sas_pattern, content)
            if matches:
                print(f"Exposed SAS Tokens: {matches}")
            else:
                print("No SAS tokens found.")
    except Exception as e:
        print(f"Error scanning file: {e}")
# Scan a sample log file
scan_for_sas_tokens("example_log.txt")
