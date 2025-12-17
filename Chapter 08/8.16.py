import boto3
from botocore.exceptions import NoCredentialsError
def upload_to_s3(file_path, bucket_name):
    s3 = boto3.client('s3')
    try:
        s3.upload_file(file_path, bucket_name, file_path)
        print(f"Backup uploaded securely to S3 bucket: {bucket_name}")
    except NoCredentialsError:
        print("AWS credentials not found.")
upload_to_s3("database_backup.sql.enc", "my-secure-bucket")
