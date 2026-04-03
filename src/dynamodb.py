from os import getenv
from boto3 import resource

"""
I tested this locally.
I removed all references before pushing to source control.
I will be using python-dotenv to load the env vars.
"""

dynamodb = resource(
    "dynamodb",
    region_name="test",
    endpoint_url="http://local-endpoint",
    aws_access_key_id="test",
    aws_secret_access_key="test"
)

table = dynamodb.Table(getenv("DYNAMODB_TABLE", "test"))

def get_all_users():
    response = table.scan()
    return response.get("Items", [])

def create_user(user):
    table.put_item(Item=user)