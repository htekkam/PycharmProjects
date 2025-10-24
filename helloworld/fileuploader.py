import boto3
from botocore.exceptions import NoCredentialsError

# Create S3 client
s3 = boto3.client('s3')

bucket_name = 'boto3-aws-integration-bucket'
file_name = 'input.txt'       # Local file
s3_key = 'uploads/input.txt'  # Path in S3

try:
    s3.upload_file(file_name, bucket_name, s3_key)
    print(f"File {file_name} uploaded to {bucket_name}/{s3_key} successfully!")
except FileNotFoundError:
    print("The file was not found.")
except NoCredentialsError:
    print("Credentials not available.")
