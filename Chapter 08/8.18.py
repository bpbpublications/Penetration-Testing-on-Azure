
import hashlib
def verify_backup(file_path, expected_hash):
    with open(file_path, "rb") as file:
        data = file.read()
        file_hash = hashlib.sha256(data).hexdigest()
    if file_hash == expected_hash:
        print("Backup integrity verified.")
    else:
        print("Backup integrity compromised!")
verify_backup("database_backup.sql.enc", "expected_hash_here")
