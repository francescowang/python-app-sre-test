from uuid import uuid4
from os import getenv
from boto3 import client

"""
I tested this locally.
I removed all references before pushing to source control.
I will be using python-dotenv to load the env vars.
"""

BUCKET = getenv("S3_BUCKET", "test")

s3 = client(
    "s3",
    region_name="test",
    endpoint_url="http://local-endpoint",
    aws_access_key_id="test",
    aws_secret_access_key="test"
)

def upload_file(file):
    file_id = str(uuid4())
    key = f"images/{file_id}.png"
    s3.upload_fileobj(file.file, BUCKET, key)
    return f"http://local-endpoint/{BUCKET}/{key}"