import boto3

# Get the service resource
ddb = boto3.resource('dynamodb', endpoint_url='http://localhost:8000')

# Table for Jira projects
project_table = ddb.create_table(
    TableName='jira_projects',
    KeySchema=[
        {
            'AttributeName': 'project_ID',
            'KeyType': 'HASH',
        }
    ],
    AttributeDefinitions=[
        {
            "AttributeName": "project_ID",
            "AttributeType": "S"
        }
    ],
    # Means nothing because this is running local, but is required to create the table
    ProvisionedThroughput={
        'ReadCapacityUnits': 5,
        'WriteCapacityUnits': 5
    }
)

# Table for Jira issues
issues_table = ddb.create_table(
    TableName='jira_issues',
    KeySchema=[
        {
            'AttributeName': 'project_ID',
            'KeyType': 'HASH',
        },
        {
            'AttributeName': 'issue_ID',
            'KeyType': 'RANGE',
        }
    ],
    AttributeDefinitions=[
        {
            "AttributeName": "project_ID",
            "AttributeType": "S"
        },
        {
            "AttributeName": "issue_ID",
            "AttributeType": "S"
        }
    ],
    # Means nothing because this is running local, but is required to create the table
    ProvisionedThroughput={
        'ReadCapacityUnits': 5,
        'WriteCapacityUnits': 5
    }
)

# Table for Confluence pages
page_table = ddb.create_table(
    TableName='confluence_pages',
    KeySchema=[
        {
            'AttributeName': 'project_ID',
            'KeyType': 'HASH',
        },
        {
            'AttributeName': 'page_ID',
            'KeyType': 'RANGE',
        }
    ],
    AttributeDefinitions=[
        {
            "AttributeName": "project_ID",
            "AttributeType": "S"
        },
        {
            "AttributeName": "page_ID",
            "AttributeType": "S"
        }
    ],
    # Means nothing because this is running local, but is required to create the table
    ProvisionedThroughput={
        'ReadCapacityUnits': 5,
        'WriteCapacityUnits': 5
    }
)


# Wait until the tables exist.
page_table.wait_until_exists()
issues_table.wait_until_exists()
project_table.wait_until_exists()



# Print out some data about the table.
print("List of Tables\n", list(ddb.tables.all()))