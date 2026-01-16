import sys
sys.path.append("...")

from fastapi.testclient import TestClient
import event_backend
import json
import os
import requests

from ..event_main import app

client = TestClient(app)

##########################################################
##                         JIRA                         ##
##########################################################

# Opening all JSON files for testing for jira
project_created = json.load(open('./event_backend_tests/project_created.json'))
project_updated = json.load(open('./event_backend_tests/project_updated.json'))
project_deleted = json.load(open('./event_backend_tests/project_deleted.json'))

issue_created_normal = json.load(open('./event_backend_tests/issue_created_normal.json'))
issue_updated_normal = json.load(open('./event_backend_tests/issue_updated_normal.json'))
issue_deleted_normal = json.load(open('./event_backend_tests/issue_deleted_normal.json'))

issue_created_shortcut = json.load(open('./event_backend_tests/issue_created_shortcut.json'))
issue_created_shortcut_update = json.load(open('./event_backend_tests/issue_created_shortcut2.json'))
issue_updated_shortcut = json.load(open('./event_backend_tests/issue_updated_shortcut.json'))
issue_deleted_shortcut = json.load(open('./event_backend_tests/issue_deleted_shortcut.json'))

issue_updated_failure = json.load(open('./event_backend_tests/issue_updated_failure.json'))

# test creating a new project
def test_create_project():
    project_id = "101"
    response = client.post("/jirawebhook/projectcreated/" + project_id, json=project_created)
    assert response.status_code == 201
    assert response.json() == {"project_id": project_id}

# test updating the previous project
def test_update_project():
    project_id = "101"
    response = client.post("/jirawebhook/projectupdated/" + project_id, json=project_updated)
    assert response.status_code == 201
    assert response.json() == {"project_id": project_id}

# test failure updating the project that does not exist
def test_update_project_failure():
    project_id = "1"
    response = client.post("/jirawebhook/projectupdated/" + project_id, json=project_updated)
    assert response.status_code == 500
    assert response.json() == {"detail": "Failed to Get Project into DB during update"}

# test creating a new issue using the normal method
def test_create_issue_normal():
    project_id = "101"
    issue_id = "1001"
    response = client.post("/jirawebhook/issuecreated/" + project_id, json=issue_created_normal)
    assert response.status_code == 201
    assert response.json() == {"issue_id": issue_id, "project_id": project_id}

# test updating the previous issue
def test_update_issue_normal():
    project_id = "101"
    issue_id = "1001"
    response = client.post("/jirawebhook/issueupdated/" + project_id, json=issue_updated_normal)
    assert response.status_code == 201
    assert response.json() == {"issue_id": issue_id, "project_id": project_id}

# test failure updating an issue that does not exist
def test_update_issue_failure():
    project_id = "101"
    response = client.post("/jirawebhook/issueupdated/" + project_id, json=issue_updated_failure)
    assert response.status_code == 500
    assert response.json() == {"detail": "Failed to Get Issue from DB during update"}

# test deleting the previous issue
def test_delete_issue_normal():
    project_id = "101"
    issue_id = "1001"
    response = client.post("/jirawebhook/issuedeleted/" + project_id, json=issue_deleted_normal)
    assert response.status_code == 201
    assert response.json() == {"issue_id": issue_id, "project_id": project_id}

# test creating a new issue using the shortcut method
def test_create_issue_shortcut():
    project_id = "101"
    issue_id = "1002"
    response = client.post("/jirawebhook/issuecreated/" + project_id, json=issue_created_shortcut)
    assert response.status_code == 201
    assert response.json() == {"issue_id": issue_id, "project_id": project_id}

    # follow up with default update triggered by Jira
    project_id = "101"
    issue_id = "1002"
    response = client.post("/jirawebhook/issueupdated/" + project_id, json=issue_created_shortcut_update)
    assert response.status_code == 201
    assert response.json() == {"issue_id": issue_id, "project_id": project_id}

# test updating the previous issue
def test_update_issue_shortcut():
    project_id = "101"
    issue_id = "1002"
    response = client.post("/jirawebhook/issueupdated/" + project_id, json=issue_updated_shortcut)
    assert response.status_code == 201
    assert response.json() == {"issue_id": issue_id, "project_id": project_id}

def test_delete_issue_shortcut():
    project_id = "101"
    issue_id = "1002"
    response = client.post("/jirawebhook/issuedeleted/" + project_id, json=issue_deleted_shortcut)
    assert response.status_code == 201
    assert response.json() == {"issue_id": issue_id, "project_id": project_id}


def test_delete_project():
    project_id = "101"
    response = client.post("/jirawebhook/projectdeleted/", json=project_deleted)
    assert response.status_code == 201
    assert response.json() == {"project_id": project_id}