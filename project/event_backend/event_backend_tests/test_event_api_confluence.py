import sys
sys.path.append("...")

import event_backend
import json
import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv
from event_backend.confluence_handler import *

load_dotenv()
CLIENT_TOKEN = os.environ.get("CLIENT_TOKEN")
CLIENT_EMAIL = os.environ.get("CLIENT_EMAIL")

# project/space details used for testing page create, update, and delete
space_id =  "6324226"
page_title = "Test Page #1"

##########################################################
##                 Test Helper Functions                ##
##########################################################
def add_page_for_testing(space_id, page_title, page_value):
    url = "https://ncstate2023spring.atlassian.net/wiki/api/v2/pages"

    auth = HTTPBasicAuth(CLIENT_EMAIL, CLIENT_TOKEN)

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json"
    }

    payload = json.dumps({
        "spaceId": space_id,
        "status": "current",
        "title": page_title,
        "parentId": None,
        "body": {
            "representation": "storage",
            "value": page_value
        }
    })

    response = requests.request(
        "POST",
        url,
        data=payload,
        headers=headers,
        auth=auth
    ).json()

    return response

def update_page_for_testing(space_id, page_title, page_value, page_id):
    url = "https://ncstate2023spring.atlassian.net/wiki/api/v2/pages/" + str(page_id)

    auth = HTTPBasicAuth(CLIENT_EMAIL, CLIENT_TOKEN)

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json"
    }

    payload = json.dumps({
        "id": page_id,
        "spaceId": space_id,
        "status": "current",
        "title": page_title,
        "parentId": None,
        "body": {
            "representation": "storage",
            "value": page_value
        },
        "version": {
            "number": 2,
        }
    })

    response = requests.request(
        "PUT",
        url,
        data=payload,
        headers=headers,
        auth=auth
    ).json()

    return response

def delete_page_for_testing(page_id):
    url = "https://ncstate2023spring.atlassian.net/wiki/api/v2/pages/" + str(page_id)

    auth = HTTPBasicAuth(CLIENT_EMAIL, CLIENT_TOKEN)

    response = requests.request(
        "DELETE",
        url,
        auth=auth
    )

    return response

##########################################################
##                   Confluence Tests                   ##
##########################################################

class TestClass:

    def test_pull_confluence_data(self):
        # First add the new page for testing
        response = add_page_for_testing(space_id, page_title, "This is test text for a test page.")
        page_id = str(response["id"])
        status = pull_confluence_data()
        expected = {"created": 1, "updated": 0, "deleted": 0}

        assert status == expected

        # Now update that page that was just added
        response = update_page_for_testing(space_id, page_title, "This is test text for a test page. This is a second test text for a test page", page_id)
        status = pull_confluence_data()
        expected = {"created": 0, "updated": 1, "deleted": 0}

        assert status == expected

        # Now update that page that was just added
        delete_page_for_testing(page_id)
        status = pull_confluence_data()
        expected = {"created": 0, "updated": 0, "deleted": 1}

        assert status == expected