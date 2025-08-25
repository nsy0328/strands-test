import boto3

session = boto3.Session()
credentials = session.get_credentials().get_frozen_credentials()

print("AWS_ACCESS_KEY_ID:", credentials.access_key)
print("AWS_SECRET_ACCESS_KEY:", credentials.secret_key)
print("AWS_SESSION_TOKEN:", credentials.token)
print("AWS_DEFAULT_REGION:", session.region_name)
