import json
import os
import requests
from requests.auth import HTTPBasicAuth
from datetime import datetime
from dateutil import parser
import sys

sys.path.append("..")
from database.db_util import *

from dotenv import load_dotenv
load_dotenv()
CLIENT_TOKEN = os.environ.get("CLIENT_TOKEN")
CLIENT_EMAIL = os.environ.get("CLIENT_EMAIL")

##########################################################
##              Confluence Helper Functions             ##
##########################################################

''' Gets the ids of all pages within a project '''
def get_all_ids(project_id):
    project_pages = get_confluence_pages_by_project(project_id)

    id_list = []
    for page in project_pages:
        id_list.append(page["JSON_data"]["page_id"])

    return id_list

''' Deletes the specified pages from within a specified project '''
def delete_pages(project_id, delete_ids):
    deleted = 0

    if (delete_ids):
        for id in delete_ids:
            try:
                delete_confluence_page(project_id, id)
                deleted += 1
            except:
                print("Dynamo Operation:     FAILED to Delete Confluence Page - " + id)

    return deleted

''' Performs GET requests using the specified confluence URL '''
def get_request(url):
    auth = HTTPBasicAuth(CLIENT_EMAIL, CLIENT_TOKEN)

    headers = {
        "Accept": "application/json"
    }

    response = requests.request(
        "GET",
        url,
        headers=headers,
        auth=auth
    )

    return requests.request("GET", url, headers=headers, auth=auth).json()

    

##########################################################
##                 Pull Confluence Data                 ##
##########################################################

def pull_confluence_data():

    # Get request for all confluence spaces
    all_spaces = get_request("https://ncstate2023spring.atlassian.net/wiki/api/v2/spaces")

    # Get all jira projects from DB
    projects = get_all_jira_projects()

    # Identify all spaces that are related to projects
    project_spaces = []
    for space in all_spaces["results"]:
        for project in projects:
            if space["key"] == project["project_key"]:
                space["project_id"] = str(project["project_id"])
                project_spaces.append(space)

    # counters for tracking changes
    created = 0 
    updated = 0
    deleted = 0

    # Make Get requests for all confluence pages under a given space
    for space in project_spaces:

        # Get request for all confluence pages within the given space
        pages = get_request("https://ncstate2023spring.atlassian.net/wiki/api/v2/spaces/" + str(space["id"]) + "/pages")

        # Get all page Ids to find pages that should be deleted
        delete_ids = get_all_ids(space["project_id"])

        # Gather page data
        for page in pages["results"]:
            insert_page = {}

            # Check if the page already exists
            try:
                old_page = get_confluence_page(space["project_id"], str(page["id"]))["Item"]["JSON_data"]

                # remove page from pages to be deleted if found
                delete_ids.remove(str(page["id"]))

                # if Version number has changed then update has occured
                if (page["version"]["number"] - 1 > int(old_page["updates_after_creation"])):
                    insert_page["page_id"] = old_page["page_id"]
                    insert_page["project_id"] = old_page["project_id"]
                    insert_page["date_created"] = old_page["date_created"]
                    insert_page["title"] = page["title"]
                    insert_page["last_update"] = parser.parse(page["version"]["createdAt"]).isoformat()
                    insert_page["updates_after_creation"] = str(page["version"]["number"] - 1)
                    insert_page["update_history"] = old_page["update_history"] + [insert_page["last_update"]]

                    # Track number of pages created
                    updated += 1
                else:
                    # If version has not changed then keep old_page details
                    insert_page = old_page

            # Case where the page does not exist
            except:
                # Fetched page data
                insert_page["page_id"] = str(page["id"])
                insert_page["project_id"] = space["project_id"]
                insert_page["date_created"] = page["createdAt"]
                insert_page["title"] = page["title"]
                insert_page["last_update"] = None
                insert_page["updates_after_creation"] = str(page["version"]["number"] - 1)
                insert_page["update_history"] = []

                # Track number of pages created
                created += 1

            # Update changed page or Add the new page to the DB
            try:
                put_confluence_page(insert_page["project_id"], insert_page["page_id"], json.dumps(insert_page))
            except:
                print("Dynamo Operation:     FAILED to Put Confluence Page - " + insert_page["page_id"])

        # Track number of deleted pages
        deleted += delete_pages(space["project_id"], delete_ids)

    return {"created": created, "updated": updated, "deleted": deleted}
