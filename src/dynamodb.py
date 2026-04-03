from os import getenv
from boto3 import resource
from dotenv import load_dotenv

load_dotenv()

dynamodb = resource(
    "dynamodb",
    region_name=getenv("AWS_REGION"),
    endpoint_url=getenv("LOCALSTACK_ENDPOINT_URL"),
    aws_access_key_id=getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=getenv("AWS_SECRET_ACCESS_KEY")
)

table = dynamodb.Table(getenv("DYNAMODB_TABLE_NAME"))

def get_all_users():
    response = table.scan()
    return response.get("Items", [])

def create_user(user):
    table.put_item(Item=user)

def get_user_by_email(email):
    response = table.scan(
        FilterExpression="email = :email",
        ExpressionAttributeValues={":email": email}
    )
    items = response.get("Items", [])
    return items[0] if items else None