
import os
import stat
def restrict_access(file_path):
    os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)
    print(f"Access restricted to owner for: {file_path}")
restrict_access("database_backup.sql.enc")
