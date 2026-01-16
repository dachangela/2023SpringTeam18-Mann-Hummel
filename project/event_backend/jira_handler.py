import json
from datetime import datetime
from dateutil import parser
import sys

sys.path.append("..")
from database.db_util import *

##########################################################
##           Handle Issue related JSON data             ##
##########################################################

def handle_issue_created_event(json_data, project_id):
    extracted_issue_data = {}

    # Assign the issue Id
    extracted_issue_data["issue_id"] = str(json_data["issue"]["id"])

    # Assign the project Id
    extracted_issue_data["project_id"] = str(project_id)

    # Assign the project Key
    extracted_issue_data["project_key"] = json_data["issue"]["fields"]["project"]["key"]

    # Extract the date the issue was created and convert to ISO format
    extracted_issue_data["date_created"] = parser.parse(json_data["issue"]["fields"]["created"]).isoformat()

    # Extract the issue type
    extracted_issue_data["issue_type"] = json_data["issue"]["fields"]["issuetype"]["name"]

    # Try to assign the sprint using custom fields 10020. 
    # If the key doesnt exist simply assume the issue is in backlog.
    try:
        extracted_issue_data["current_sprint"] = json_data["issue"]["fields"]["customfield_10020"][0]["name"]

        try:
            # If in a sprint then extract the sprint start date
            extracted_issue_data["sprint_start_date"] = json_data["issue"]["fields"]["customfield_10020"][0]["startDate"]

            # If in a sprint then extract the sprint end date
            extracted_issue_data["sprint_end_date"] = json_data["issue"]["fields"]["customfield_10020"][0]["endDate"]
        
        except KeyError:
            extracted_issue_data["sprint_start_date"] = None
            extracted_issue_data["sprint_end_date"] = None

        # Not in Backlog
        extracted_issue_data["in_backlog"] = False
    except TypeError:
        # In Backlog
        extracted_issue_data["in_backlog"] = True

    # Start the sprint/backlog history
    extracted_issue_data["sprint_backlog_history"] = []

    # Assign the current status (where the issue currently is in the board)
    extracted_issue_data["current_status"] = json_data["issue"]["fields"]["status"]["name"]

    # Start the status (board) history
    extracted_issue_data["status_history"] = []

    # Put the finished JSON into the database
    try:
        put_jira_issue(str(extracted_issue_data["project_id"]), str(extracted_issue_data["issue_id"]), json.dumps(extracted_issue_data))
        print("Dynamo Operation:     Put Jira Issue - " + str(extracted_issue_data["issue_id"]))
        return {"issue_id": str(extracted_issue_data["issue_id"]), "project_id": str(extracted_issue_data["project_id"])}
    except:
        print("Dynamo Operation:     FAILED to Put Jira Issue - " + str(extracted_issue_data["issue_id"]))
        return {"Failed": "Put"}



def handle_issue_updated_event(json_data, project_id):
    # retrieve issue from DB
    issue_id = json_data["issue"]["id"]
    try:
        retrieved_issue_data = get_jira_issue(str(project_id), str(issue_id))["Item"]["JSON_data"]
    except:
        print("Dynamo Operation:     FAILED to Get Jira Issue for Update - " + issue_id)
        return {"Failed": "Get"}
    
    # Keep track of old sprint data
    if (retrieved_issue_data["in_backlog"]):
        old_sprint = "Backlog"
    else:
        old_sprint = retrieved_issue_data["current_sprint"]

    # Update the issue type
    retrieved_issue_data["issue_type"] = json_data["issue"]["fields"]["issuetype"]["name"]

    # Try to assign the sprint using custom fields 10020. 
    # If the key doesnt exist simply assume the issue is in backlog.
    try:
        retrieved_issue_data["current_sprint"] = json_data["issue"]["fields"]["customfield_10020"][0]["name"]
        current_sprint = retrieved_issue_data["current_sprint"]

        try:
            # If in a sprint then extract the sprint start date
            retrieved_issue_data["sprint_start_date"] = json_data["issue"]["fields"]["customfield_10020"][0]["startDate"]

            # If in a sprint then extract the sprint end date
            retrieved_issue_data["sprint_end_date"] = json_data["issue"]["fields"]["customfield_10020"][0]["endDate"]
        
        except KeyError:
            retrieved_issue_data["sprint_start_date"] = None
            retrieved_issue_data["sprint_end_date"] = None

        # Not in Backlog
        retrieved_issue_data["in_backlog"] = False
    except TypeError:
        # In Backlog
        retrieved_issue_data["in_backlog"] = True
        current_sprint = "Backlog"

    # check if this was created using shortcut (compare the time difference between create and update) 
    # and if a transition has happened in sprint backlog position
    if((parser.parse(json_data["issue"]["fields"]["updated"]) - parser.parse(retrieved_issue_data["date_created"])).total_seconds() >= 1 and old_sprint != current_sprint):
            retrieved_issue_data["sprint_backlog_history"].append({"from": old_sprint, "to": current_sprint, "timestamp": datetime.fromtimestamp(json_data["timestamp"] / 1000.0).isoformat()})

    # Assign the current status (where the issue currently is in the board)
    old_status = retrieved_issue_data["current_status"]
    retrieved_issue_data["current_status"] = json_data["issue"]["fields"]["status"]["name"]

    # If status has changed update status history
    if (old_status != retrieved_issue_data["current_status"]):
        retrieved_issue_data["status_history"].append({"from": old_status, "to": retrieved_issue_data["current_status"], "timestamp": datetime.fromtimestamp(json_data["timestamp"] / 1000.0).isoformat()})

    # Put the finished JSON back into the database
    try:
        put_jira_issue(str(retrieved_issue_data["project_id"]), str(retrieved_issue_data["issue_id"]), json.dumps(retrieved_issue_data))
        print("Dynamo Operation:     Put Jira Issue for Update - " + str(retrieved_issue_data["issue_id"]))
        return {"issue_id": str(retrieved_issue_data["issue_id"]), "project_id": str(retrieved_issue_data["project_id"])}
    except:
        print("Dynamo Operation:     FAILED to Put Jira Issue for Update - " + str(retrieved_issue_data["issue_id"]))
        return {"Failed": "Put"}



def handle_issue_deleted_event(json_data, project_id):
    # delete the issue
    delete_status = delete_jira_issue(str(project_id), str(json_data["issue"]["id"]))
    if (str(delete_status["ResponseMetadata"]["HTTPStatusCode"]) == "200"):
        print("Dynamo Operation:     Deleted Jira Issue - " + str(json_data["issue"]["id"]))
        return {"issue_id": str(json_data["issue"]["id"]), "project_id": str(project_id)}
    else:
        print("Dynamo Operation:     FAILED to Delete Jira Issue - " + str(json_data["issue"]["id"]))
        return {"Failed": "Delete"}


##########################################################
##           Handle Project related JSON data           ##
##########################################################

def handle_project_created_event(json_data, project_id):
    extracted_project_data = {}
    
    # Assign the project Id
    extracted_project_data["project_id"] = str(project_id)

    # Assign the project name
    extracted_project_data["project_name"] = json_data["project"]["name"]

    # Assign the project key
    extracted_project_data["project_key"] = json_data["project"]["key"]

    # Assign the project creation date
    extracted_project_data["date_created"] = datetime.fromtimestamp(json_data["timestamp"] / 1000.0).isoformat()

    # Put the project into the database
    try:
        put_jira_project(str(project_id), json.dumps(extracted_project_data))
        print("Dynamo Operation:     Put Jira Project - " + str(project_id))
        return {"project_id": str(project_id)}
    except:
        print("Dynamo Operation:     FAILED to Put Jira Project - " + str(project_id))
        return {"Failed": "Put"}



def handle_project_updated_event(json_data, project_id):
    # retrieve project from DB
    try:
        retrieved_project_data = get_jira_project(str(project_id))["Item"]["JSON_data"]
    except:
        print("Dynamo Operation:     FAILED to Get Jira Project for Update - " + project_id)
        return {"Failed": "Get"}

    # Assign the project name
    retrieved_project_data["project_name"] = json_data["project"]["name"]

    # Assign the project key
    retrieved_project_data["project_key"] = json_data["project"]["key"]

    # update project
    try:
        put_jira_project(str(project_id), json.dumps(retrieved_project_data))
        print("Dynamo Operation:     Put Jira Project for Update - " + str(project_id))
        return {"project_id": str(project_id)}
    except:
        print("Dynamo Operation:     FAILED to Put Jira Project for Update - " + str(project_id))
        return {"Failed": "Put"}



def handle_project_deleted_event(json_data):
    # delete the project
    delete_status = delete_jira_project(str(json_data["project"]["id"]))
    if (str(delete_status["ResponseMetadata"]["HTTPStatusCode"]) == "200"):
        print("Dynamo Operation:     Deleted Jira Project - " + str(json_data["project"]["id"]))
        return {"project_id": str(json_data["project"]["id"])}
    else:
        print("Dynamo Operation:     FAILED to Delete Jira Project - " + str(json_data["project"]["id"]))
        return {"Failed": "Delete"}



# def handle_board_configuration_changed(json_data):
#     # update the changes in board configuration

#     # project id of the project board updated
#     # print(json_data)
#     project_id = json_data["configuration"]["filter"]["id"]

#     # get all issues that fall under this project and update with the changes to status history and current
#     issues = get_jira_issues_by_project(project_id)
#     for issue in issues:
#         statushistory = issue["JSON_data"]["status_history"]
#         issue_id = issue["issue_ID"]
#         for change in statushistory:
#             # if change["from"] == "Ready For Development" or change["to"] == "Ready For Development":
#             #     retrieved_issue_data = get_jira_issue(str(project_id), str(issue_id))["Item"]["JSON_data"]
#             #     for transition in retrieved_issue_data["status_history"]:
#             #         print(transition["from"])
#             #         print(transition["to"])

#             if change["from"] == "Reworked Required" or change["to"] == "Reworked Required":
#                 retrieved_issue_data = get_jira_issue(str(project_id), str(issue_id))["Item"]["JSON_data"]
#                 count = 0
#                 for transition in retrieved_issue_data["status_history"]:
#                     if transition["from"] == "Reworked Required":
#                         print(retrieved_issue_data["status_history"][count]["from"])
#                         retrieved_issue_data["status_history"][count]["from"] = "Rework Required"
#                         print(retrieved_issue_data["status_history"][count]["from"])
#                     if transition["to"] == "Reworked Required":
#                         print(retrieved_issue_data["status_history"][count]["to"])
#                         retrieved_issue_data["status_history"][count]["to"] = "Rework Required"
#                         print(retrieved_issue_data["status_history"][count]["to"])
#                     count += 1
#                 put_jira_issue(str(retrieved_issue_data["project_id"]), str(retrieved_issue_data["issue_id"]), json.dumps(retrieved_issue_data))