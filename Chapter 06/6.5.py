From azure. Storage.blob import generate_blob_sas, BlobSasPermissions
from datetime import datetime, time delta
def generate_sas_token(account_name, account_key, container_name, blob_name):
    try:
        sas_token = generate_blob_sas(
            account_name=account_name,
            account_key=account_key,
            container_name=container_name,
            blob_name=blob_name,
            permission=BlobSasPermissions(read=True),
            expiry=datetime.utcnow() + time delta(hours=1)  # 1-hour expiry
        )
        print(f"SAS Token: {sas_token}")
        return sas_token
    except Exception as e:
        print(f"Error generating SAS token: {e}")
# Generate SAS for a specific blob
generate_sas_token("your_account_name", "your_account_key", "example-container", "example-blob")
