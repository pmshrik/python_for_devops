import boto3
from pathlib import Path

s3 = boto3.client("s3")

for bucket in s3.list_buckets()["Buckets"]:
    print(bucket["Name"])

file_name = Path(r"D:\workspace\python_for_devops\env\api.py")
object_name = "api.py"
bucket_name = "boto3-uploads-001"  # match the bucket name printed above

s3.upload_file(str(file_name), bucket_name, object_name)
print("Upload complete.")

def upload_file_to_s3(file_path, bucket_name, object_name):
    response = s3.upload_file(file_path, bucket_name, object_name)
    return response.json()