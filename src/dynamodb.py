from os import getenv
from boto3 import resource as dynamodb_resource
from dotenv import load_dotenv

load_dotenv()

_dynamodb = None
_table = None

def _get_table():
    global _dynamodb, _table
    if _table is None:
        _dynamodb = dynamodb_resource(
            "dynamodb",
            region_name=getenv("AWS_REGION"),
            endpoint_url=getenv("LOCALSTACK_ENDPOINT_URL"),
            aws_access_key_id=getenv("AWS_ACCESS_KEY_ID"),
            aws_secret_access_key=getenv("AWS_SECRET_ACCESS_KEY")
        )
        _table = _dynamodb.Table(getenv("DYNAMODB_TABLE_NAME"))
    return _table

def get_all_users():
    table = _get_table()
    response = table.scan()
    return response.get("Items", [])

def create_user(user):
    table = _get_table()
    table.put_item(Item=user)

def get_user_by_email(email):
    table = _get_table()
    response = table.scan(
        FilterExpression="email = :email",
        ExpressionAttributeValues={":email": email}
    )
    items = response.get("Items", [])
    return items[0] if items else None

def _reset_clients():
    global _table
    _table = None