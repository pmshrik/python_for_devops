import boto3

s3 = boto3.client("s3")

bucket_name = "boto3-uploads-001"
backup_name = "api.py"

try:
    s3.head_object(Bucket=bucket_name, Key=backup_name)
    print(f"Backup '{backup_name}' exists in bucket '{bucket_name}'.")

except s3.exceptions.ClientError as e:
    if e.response['Error']['Code'] == '404':
        print(f"Backup '{backup_name}' does not exist in bucket '{bucket_name}'.")
    else:
        print(f"Error checking backup: {e}")