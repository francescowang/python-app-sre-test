# Python App - SRE Test

# Overview

Building a simple API that allows users to create and retrieve user profiles from an s3 bucket, including uploading an avatar image. The API uses FastAPI for the web framework, LocalStack to emulate AWS services (DynamoDB and S3), and Docker for containerisation.


## Tools Used

- Python
- LocalStack
- Docker

## For MacOS
```sh
brew install localstack/tap/localstack-cli
localstack --version
localstack auth set-token <YOUR_AUTH_TOKEN>
localstack start
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## For Linux
```sh
# x86-64
curl --output localstack-cli-4.14.0-linux-amd64-onefile.tar.gz \
    --location https://github.com/localstack/localstack-cli/releases/download/v4.14.0/localstack-cli-4.14.0-linux-amd64-onefile.tar.gz

# ARM64
curl --output localstack-cli-4.14.0-linux-arm64-onefile.tar.gz \
    --location https://github.com/localstack/localstack-cli/releases/download/v4.14.0/localstack-cli-4.14.0-linux-arm64-onefile.tar.gz

# Extract it
sudo tar xvzf localstack-cli-4.14.0-linux-*-onefile.tar.gz -C /usr/local/bin
```

- [More info about LocalStack Installation Guide](https://docs.localstack.cloud/aws/getting-started/installation/)

---

## Create S3 Bucket and DynamoDB Table
```sh
aws --endpoint-url=<local-endpoint> s3 mb s3://<s3_bucket_name>

aws --endpoint-url=<local-endpoint> dynamodb create-table \
  --table-name <dynamodb_table_name> \
  --key-schema AttributeName=id,KeyType=HASH \
  --attribute-definitions AttributeName=id,AttributeType=S \
  --billing-mode PAY_PER_REQUEST \
  --region <region>
```

## Verify resources
```sh
# aws --endpoint-url=<local-endpoint> s3 ls
# aws --endpoint-url=<local-endpoint> dynamodb list-tables

awslocal s3 ls
awslocal dynamodb list-tables

aws --endpoint-url=<local-endpoint> s3 ls s3://<s3_bucket_name>
aws --endpoint-url=<local-endpoint> dynamodb scan --table-name <dynamodb_table_name> --region <region> --output json
```

## Debugging

```sh
lsof -i :8000
kill -9 <PID>

# or
cd scripts
chmod +x kill_port-8000.sh
./kill_port-8000.sh
```

## Testing the API
```sh
PYTHONPATH=src python -m pytest -q
```

## Testing using curl

```sh
# Test the health endpoint
curl "http://localhost:8000/health"

# Create a user with avatar
curl -X POST "http://localhost:8000/users" \
  -F "name=test" \
  -F "email=testuser@email.com" \
  -F "avatar=@images/testuser-avatar.png" | jq

# Get all users
curl "http://localhost:8000/users" | jq

# Get specific user by email
curl "http://localhost:8000/users/email=testuser@email.com" | jq
```

## Running the API server
```sh
PYTHONPATH=src uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Docker Compose Up

```sh
docker compose up --build -d
```

## References
- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [Boto3 Documentation](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)
- [LocalStack Documentation](https://docs.localstack.cloud/)
- [FastAPI 0.78.0 Release Notes](https://github.com/fastapi/fastapi/releases/tag/0.78.0)
- [Query Parameters and String Validations](https://fastapi.tiangolo.com/tutorial/query-params-str-validations/)
- [Boto3 S3 Client upload_fileobj](https://docs.aws.amazon.com/boto3/latest/reference/services/s3/client/upload_fileobj.html)
- [Boto3 DynamoDB Client scan](https://docs.aws.amazon.com/boto3/latest/reference/services/dynamodb/client/scan.html)
- [DynamoDB Global Secondary Indexes (GSI)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GSI.html)
- [Intercepting URLs](https://docs.getmoto.org/en/latest/docs/contributing/development_tips/urls.html)
- [Pytest Monkeypatch](https://docs.pytest.org/en/stable/_modules/_pytest/monkeypatch.html#monkeypatch)
- [DynamoDB Partitions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.Partitions.html)
- [Python FastAPI package python-multipart installed but not found](https://stackoverflow.com/questions/76659992/python-fastapi-package-python-multipart-installed-but-not-found)
- [FastAPI Multipart Intro](https://multipart.fastapiexpert.com/)
