import boto3

session = boto3.Session()
creds = session.get_credentials().get_frozen_credentials()

print("Access Key:", creds.access_key)
print("Secret Key:", creds.secret_key[:6] + "********")
print("Profile:", session.profile_name)
print("Region:", session.region_name)
