# This is the folder for the DynamoDB Database

## Configure aws for DynamoDB
aws configure 
AWS Access Key ID [None]: "fakeMyKeyId"
AWS Secret Access Key [None]: "fakeSecretAccessKey"
Default region name [None]: x
Default output format [None]:

## Run docker compose
sudo docker-compose up -d

## List tables with aws-cli
aws dynamodb list-tables --endpoint-url http://localhost:8000
aws dynamodb list-tables --endpoint-url http://dynamodb:8000

## To View Table Contents
aws dynamodb scan --table-name jira_projects --endpoint-url http://localhost:8000
aws dynamodb scan --table-name jira_issues --endpoint-url http://localhost:8000
aws dynamodb scan --table-name confluence_pages --endpoint-url http://localhost:8000

aws dynamodb scan --table-name jira_projects --endpoint-url http://dynamodb:8000
aws dynamodb scan --table-name jira_issues --endpoint-url http://dynamodb:8000
aws dynamodb scan --table-name confluence_pages --endpoint-url http://dynamodb:8000