import boto3, os

print("=== ENVIRONMENT VARIABLES ===")
print("AWS_ACCESS_KEY_ID:", os.environ.get("AWS_ACCESS_KEY_ID"))
print("AWS_SECRET_ACCESS_KEY:", os.environ.get("AWS_SECRET_ACCESS_KEY"))
print("AWS_PROFILE:", os.environ.get("AWS_PROFILE"))
print()

print("=== BOTO3 SESSION CREDS ===")
session = boto3.Session()
creds = session.get_credentials().get_frozen_credentials()
print("Access key in use:", creds.access_key)
print("Region:", session.region_name)
print("Profile name:", session.profile_name)
