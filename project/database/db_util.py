import boto3
import json
from boto3.dynamodb.conditions import Key

# Get the service resource
# This method only works with the "/project/docker-compose.yml" file to ensure that the API Backend and Event Backend Uvicorn Servers can communicate with the database
# If you need to test the system please read below in order to test
ddb = boto3.resource('dynamodb', aws_access_key_id="anything", aws_secret_access_key="anything", region_name="x", endpoint_url='http://dynamodb:8000')

##############################################################
##              ***Before Running Tests***                  ##                       
##############################################################
# If you want to run the test you must change the Amazon DynamoDB endpoint_url to "http://localhost:8000"
# Before running the test you must also start the database using the "/database/docker-compose.yml" file
# ddb = boto3.resource('dynamodb', aws_access_key_id="anything", aws_secret_access_key="anything", region_name="x", endpoint_url='http://localhost:8000')

# Import tables to be used in util functions
jira_projects = ddb.Table('jira_projects')
jira_issues = ddb.Table('jira_issues')
confluence_pages = ddb.Table('confluence_pages')

# Puts a jira project into the jira_projects table
def put_jira_project(project_ID, json_data):
    json_project = json.loads(json_data)
    jira_projects.put_item(
        Item = {
            'project_ID': project_ID,
            'JSON_data': json_project
        }
    )

# Puts a jira issue into the jira_issues tables
def put_jira_issue(project_ID, issue_ID, json_data):
    json_issue = json.loads(json_data)
    jira_issues.put_item(
        Item = {
            'project_ID': project_ID,
            'issue_ID': issue_ID,
            'JSON_data': json_issue
        }
    )

# Gets all Jira Projects
def get_all_jira_projects():
    response = jira_projects.scan()
    p = response

    while 'LastEvaluatedKey' in response:
        response = jira_projects.scan(ExclusiveStartKey=response["LastEvaluatedKey"])
        p["Items"].extend(response["Items"])
    
    # Combine all JSON Data into easily accessible format
    new_list = []
    for dictionary in p["Items"]:
        new_list.append(dictionary["JSON_data"])
    
    return new_list
    
# Gets a jira project by project ID
def get_jira_project(project_ID):
    p = jira_projects.get_item(
        Key={
            'project_ID': project_ID
        }
    )
    return p

# Gets a jira issue by project ID and issue ID
def get_jira_issue(project_ID, issue_ID):
    i = jira_issues.get_item(
        Key={
            'project_ID': project_ID,
            'issue_ID': issue_ID
        }
    )
    return i

# Gets all jira issues by project ID
def get_jira_issues_by_project(project_ID):
    i = jira_issues.query(
        KeyConditionExpression=Key('project_ID').eq(project_ID)
    )
    return i['Items']

# Deletes a jira project by project ID
def delete_jira_project(project_ID):
    p = jira_projects.delete_item(
        Key={
            'project_ID': project_ID
        }
    )
    return p

# Deletes a jira issue by project ID and issue ID
def delete_jira_issue(project_ID, issue_ID):
    i = jira_issues.delete_item(
        Key={
            'project_ID': project_ID,
            'issue_ID': issue_ID,
        }
    )
    return i

# Puts a confluence page into the database
def put_confluence_page(project_ID, page_ID, json_data):
    json_page = json.loads(json_data)
    confluence_pages.put_item(
        Item = {
            'project_ID': project_ID,
            'page_ID': page_ID,
            'JSON_data': json_page
        }
    )

# Gets a confluence page by project ID and page ID
def get_confluence_page(project_ID, page_ID):
    c = confluence_pages.get_item(
        Key={
            'project_ID': project_ID,
            'page_ID': page_ID
        }
    )
    return c

# Gets all confluence pages by project ID
def get_confluence_pages_by_project(project_ID):
    c = confluence_pages.query(
        KeyConditionExpression=Key('project_ID').eq(project_ID)
    )
    return c['Items']

# Deletes a confluence page by project ID and page ID
def delete_confluence_page(project_ID, page_ID):
    c = confluence_pages.delete_item(
        Key={
            'project_ID': project_ID,
            'page_ID': page_ID,
        }
    )
    return c