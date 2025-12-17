import os
import shutil
def simulate_recovery(backup_path, recovery_path):
    if os.path.exists(recovery_path):
        shutil.rmtree(recovery_path)
    os.makedirs(recovery_path)

    shutil.copy(backup_path, recovery_path)
    print(f"Backup restored to: {recovery_path}")
simulate_recovery("database_backup.sql.enc", "recovered_data/")
