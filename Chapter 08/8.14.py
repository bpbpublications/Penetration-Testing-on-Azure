from cryptography. fernet import Fernet
def generate_key():
    key = Fernet.generate_key()
    with open("backup_key.key", "wb") as key_file:
        key_file.write(key)
    print("Encryption key generated and saved.")
def encrypt_backup(file_path):
    with open("backup_key.key", "rb") as key_file:
        key = key_file.read()
    cipher = Fernet(key)
    with open(file_path, "rb") as file:
        data = file.read()
    encrypted_data = cipher.encrypt(data)

    with open(file_path + ".enc", "wb") as encrypted_file:
        encrypted_file.write(encrypted_data)
    print(f"Backup file encrypted: {file_path}.enc")
generate_key()
encrypt_backup("database_backup.sql")
