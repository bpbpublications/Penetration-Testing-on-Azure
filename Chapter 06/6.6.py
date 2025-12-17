From azure. Storage.blob import generate_blob_sas, BlobSasPermissions
from datetime import datetime, timedelta
def generate_read_only_sas(account_name, account_key, container_name, blob_name):
    try:
        sas_token = generate_blob_sas(
            account_name=account_name,
            account_key=account_key,
            container_name=container_name,
            blob_name=blob_name,
            permission=BlobSasPermissions(read=True),
            expiry=datetime.utcnow() + time delta(hours=1),  # 1-hour expiry
        )
        print(f"Read-Only SAS Token: {sas_token}")
        return sas_token
    except Exception as e:
        print(f"Error generating SAS token: {e}")
# Generate SAS for a specific blob
generate_read_only_sas("your_account_name", "your_account_key", "example-container", "example-blob")
