from uuid import uuid4
from os import getenv
from boto3 import client
from dotenv import load_dotenv

load_dotenv()

s3 = client(
    "s3",
    region_name=getenv("AWS_REGION"),
    endpoint_url=getenv("LOCALSTACK_ENDPOINT_URL"),
    aws_access_key_id=getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=getenv("AWS_SECRET_ACCESS_KEY")
)

BUCKET = getenv("S3_BUCKET_NAME")

def upload_file(file):
    file_id = str(uuid4())
    key = f"images/{file_id}.png"
    s3.upload_fileobj(file.file, BUCKET, key)
    return f"{getenv('LOCALSTACK_ENDPOINT_URL')}/{BUCKET}/{key}"