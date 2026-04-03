from uuid import uuid4
from os import getenv
from boto3 import client as s3_client
from dotenv import load_dotenv

load_dotenv()

_s3 = None
BUCKET = getenv("S3_BUCKET_NAME")

def _get_s3_client():
    global _s3
    if _s3 is None:
        _s3 = s3_client(
            "s3",
            region_name=getenv("AWS_REGION"),
            endpoint_url=getenv("LOCALSTACK_ENDPOINT_URL"),
            aws_access_key_id=getenv("AWS_ACCESS_KEY_ID"),
            aws_secret_access_key=getenv("AWS_SECRET_ACCESS_KEY")
        )
    return _s3

def upload_file(file):
    s3 = _get_s3_client()
    file_id = str(uuid4())
    key = f"images/{file_id}.png"
    s3.upload_fileobj(file.file, BUCKET, key)
    return f"{getenv('LOCALSTACK_ENDPOINT_URL')}/{BUCKET}/{key}"

def _reset_client():
    global _s3
    _s3 = None