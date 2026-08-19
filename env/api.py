from fastapi import FastAPI
from system_info import system_details
import boto3

s3 = boto3.resource("s3")

app = FastAPI(title="My API")

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/metrics")
def metrics():
    """
    Get system metrics such as CPU, memory, and disk usage.

    """

    return system_details()

@app.get("/aws/s3")
def get_buckets():
    buckets = []
    for bucket in s3.buckets.all():
        buckets.append(bucket.name)
    return {"buckets": buckets}

