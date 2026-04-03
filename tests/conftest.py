import boto3
import pytest
from fastapi.testclient import TestClient
from moto import mock_aws
from src.main import app
from src import dynamodb, s3


TEST_REGION = "pytest-aws-region"
TEST_TABLE_NAME = "pytest-mock-users-table"
TEST_BUCKET_NAME = "pytest-mock-avatars-bucket"

@pytest.fixture
def client():
    """Provides a reusable FastAPI TestClient."""
    return TestClient(app)

# Base Environment Fixture
@pytest.fixture
def mock_aws_env(monkeypatch):
    """Establishes a safe, isolated environment before any AWS services boot."""
    monkeypatch.delenv("LOCALSTACK_ENDPOINT_URL", raising=False)
    monkeypatch.setenv("AWS_ACCESS_KEY_ID", "testing")
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "testing")
    monkeypatch.setenv("AWS_REGION", TEST_REGION)
    monkeypatch.setenv("DYNAMODB_TABLE_NAME", TEST_TABLE_NAME)
    monkeypatch.setenv("S3_BUCKET_NAME", TEST_BUCKET_NAME)
    
    with mock_aws():
        yield

# DynamoDB Fixture
@pytest.fixture
def mock_dynamodb(mock_aws_env):
    """Provisions the mock DynamoDB table."""
    dynamodb._reset_clients()
    
    db = boto3.resource("dynamodb", region_name=TEST_REGION)
    db.create_table(
        TableName=TEST_TABLE_NAME,
        KeySchema=[{"AttributeName": "id", "KeyType": "HASH"}],
        AttributeDefinitions=[{"AttributeName": "id", "AttributeType": "S"}],
        BillingMode="PAY_PER_REQUEST"
    )
    
    yield
    dynamodb._reset_clients()

# S3 Fixture
@pytest.fixture
def mock_s3(mock_aws_env):
    """Provisions the mock S3 bucket."""
    s3._reset_client()
    
    s3_client = boto3.client("s3", region_name=TEST_REGION)
    s3_client.create_bucket(
        Bucket=TEST_BUCKET_NAME,
        CreateBucketConfiguration={"LocationConstraint": TEST_REGION}
    )
    
    yield
    s3._reset_client()