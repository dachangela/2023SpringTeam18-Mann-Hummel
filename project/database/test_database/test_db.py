import os
import sys
import pytest
import boto3
import json
sys.path.append("...")
from project.database.db_util import *
import project.database



# Test Class for automated testing of db_util.py methods.
# Tests our DB functions to ensure that the data transfer from our Webhooks using our parser to our DB meets our expectations.
class TestClass:
    # Tests putting a Jira project into the database.
    # Asserts that the database begins empty and after the put function an item is now in the database.
    # Asserts that the item in the database is the one that was sent using the put.
    def test_put_jira_project(self):
        # Gets the current table item count.
        table_item_count = jira_projects.item_count

        print(table_item_count)

        # Puts a project into the database.
        pid = "90002"
        json_data = json.dumps({'project_id': '90002', 'project_name': 'Project for Testing 1', 'project_key': 'PfT', 'date_created': '3023-03-02T11:02:54.656000'})
        put_jira_project(str(pid), json_data)

        print(jira_projects.item_count)

        # Ensures the item was placed in the table.
        assert jira_projects.item_count == (table_item_count + 1)

        # Gets the response for the item placed into the table via Boto3.
        response = jira_projects.get_item(
            Key={
                'project_ID': pid
            }
        )

        # Checks that the item retrieved from the table was the project put into the table via our put function.
        assert response["Item"]["project_ID"] == "90002"

        # Clears the inserted project from the database.
        delete_jira_project(pid)

    # Tests putting a Jira issue into the database.
    # Asserts that the database begins empty and after the put function an item is now in the database.
    # Asserts that the item in the database is the one that was sent using the put.
    def test_put_jira_issue(self):
        # Gets the current table item count.
        table_item_count = jira_issues.item_count

        # Puts an issue into the database using our put function.
        pid = "90002"
        issueID = "90131"
        json_data = json.dumps({'current_sprint': 'SDPAT Sprint 4', 'issue_id': '90131', 'project_id': '90002', 'sprint_end_date': None, 'project_key': 'PfT', 'date_created': '3023-03-02T09:26:13.076000-05:00', 'in_backlog': False, 'sprint_backlog_history': [{'from': 'SDPAT Sprint 2', 'to': 'SDPAT Sprint 3', 'timestamp': '3023-03-02T09:26:27.033000'}, {'from': 'SDPAT Sprint 3', 'to': 'SDPAT Sprint 4', 'timestamp': '3023-03-02T09:26:32.159000'}], 'issue_type': 'Bug', 'status_history': [{'from': 'To Do', 'to': 'In Progress', 'timestamp': '3023-03-02T09:26:34.942000'}, {'from': 'In Progress', 'to': 'In Testing', 'timestamp': '3023-03-02T09:26:37.774000'}, {'from': 'In Testing', 'to': 'PO Review', 'timestamp': '3023-03-02T09:26:42.065000'}, {'from': 'PO Review', 'to': 'REady for deployment', 'timestamp': '3023-03-02T09:26:44.168000'}], 'current_status': 'REady for deployment', 'sprint_start_date': None})
        put_jira_issue(str(pid), str(issueID), json_data)

        # Ensures the item was placed in the table.
        assert jira_issues.item_count == (table_item_count + 1)

        # Gets the response for the item placed into the table via Boto3.
        response = jira_issues.get_item(
            Key={
                'project_ID': pid,
                'issue_ID': issueID
            }
        )

        # Checks that the item retrieved from the table was the issue put into the table via our put function.
        assert response["Item"]["project_ID"] == "90002"
        assert response["Item"]["issue_ID"] == "90131"

        # Clears the inserted issue from the database.
        delete_jira_issue(pid, issueID)

    # Tests getting a Jira project from the database.
    # Asserts that an item is in the database and that the values retrieved are the ones expected.
    def test_get_jira_project(self):
        # Gets the current table item count.
        table_item_count = jira_projects.item_count

        # Puts a project into the database using our put function.
        pid = "90002"
        json_data = json.dumps({'project_id': '90002', 'project_name': 'Project for Testing 1', 'project_key': 'PfT', 'date_created': '3023-03-02T11:02:54.656000'})
        put_jira_project(str(pid), json_data)

        # Ensures the item was placed in the table.
        assert jira_projects.item_count == (table_item_count + 1)

        # Retrieves the project from the table using our get function.
        retrieved_data = get_jira_project(str(pid))

        # Checks that the retrieved item from our get function was the project we put in.
        assert retrieved_data["Item"]["project_ID"] == "90002"
        assert retrieved_data["Item"]["JSON_data"]["project_name"] == "Project for Testing 1"
        assert retrieved_data["Item"]["JSON_data"]["project_key"] == "PfT"

        # Clears the inserted project from the database.
        delete_jira_project(pid)

    # Tests getting a Jira issue from the database.
    # Asserts that an item is in the database and that the values retrieved are the ones expected.
    def test_get_jira_issue(self):
        # Gets the current table item count.
        table_item_count = jira_issues.item_count

        # Puts an issue into the database using our put function.
        pid = "90002"
        issueID = "90131"
        json_data = json.dumps({'current_sprint': 'SDPAT Sprint 4', 'issue_id': '90131', 'project_id': '90002', 'sprint_end_date': None, 'project_key': 'PfT', 'date_created': '3023-03-02T09:26:13.076000-05:00', 'in_backlog': False, 'sprint_backlog_history': [{'from': 'SDPAT Sprint 2', 'to': 'SDPAT Sprint 3', 'timestamp': '3023-03-02T09:26:27.033000'}, {'from': 'SDPAT Sprint 3', 'to': 'SDPAT Sprint 4', 'timestamp': '3023-03-02T09:26:32.159000'}], 'issue_type': 'Bug', 'status_history': [{'from': 'To Do', 'to': 'In Progress', 'timestamp': '3023-03-02T09:26:34.942000'}, {'from': 'In Progress', 'to': 'In Testing', 'timestamp': '3023-03-02T09:26:37.774000'}, {'from': 'In Testing', 'to': 'PO Review', 'timestamp': '3023-03-02T09:26:42.065000'}, {'from': 'PO Review', 'to': 'REady for deployment', 'timestamp': '3023-03-02T09:26:44.168000'}], 'current_status': 'REady for deployment', 'sprint_start_date': None})
        put_jira_issue(str(pid), str(issueID), json_data)

        # Ensures the item was placed in the table.
        assert jira_issues.item_count == (table_item_count + 1)

        # Retrieves the issue from the table using our get function.
        retrieved_data = get_jira_issue(str(pid), str(issueID))

        # Checks that the retrieved item from our get function was the issue we put in.
        assert retrieved_data["Item"]["project_ID"] == "90002"
        assert retrieved_data["Item"]["issue_ID"] == "90131"
        assert retrieved_data["Item"]["JSON_data"]["current_sprint"] == "SDPAT Sprint 4"
        assert retrieved_data["Item"]["JSON_data"]["project_key"] == "PfT"

        # Clears the inserted issue from the database.
        delete_jira_issue(pid, issueID)

    # Tests getting multiple Jira issues from the database by project id.
    # Asserts that multiple items are in the database and that multiple issues are retrieved.
    def test_get_jira_issues_by_project_id(self):
        # Gets the current table item count.
        table_item_count = jira_issues.item_count

        pid = "90002"
        issueID = "90131"
        issueID2 = "90137"
        json_data = json.dumps({'current_sprint': 'SDPAT Sprint 4', 'issue_id': '90131', 'project_id': '90002', 'sprint_end_date': None, 'project_key': 'PfT', 'date_created': '3023-03-02T09:26:13.076000-05:00', 'in_backlog': False, 'sprint_backlog_history': [{'from': 'SDPAT Sprint 2', 'to': 'SDPAT Sprint 3', 'timestamp': '3023-03-02T09:26:27.033000'}, {'from': 'SDPAT Sprint 3', 'to': 'SDPAT Sprint 4', 'timestamp': '3023-03-02T09:26:32.159000'}], 'issue_type': 'Bug', 'status_history': [{'from': 'To Do', 'to': 'In Progress', 'timestamp': '3023-03-02T09:26:34.942000'}, {'from': 'In Progress', 'to': 'In Testing', 'timestamp': '3023-03-02T09:26:37.774000'}, {'from': 'In Testing', 'to': 'PO Review', 'timestamp': '3023-03-02T09:26:42.065000'}, {'from': 'PO Review', 'to': 'REady for deployment', 'timestamp': '3023-03-02T09:26:44.168000'}], 'current_status': 'REady for deployment', 'sprint_start_date': None})
        json_data2 = json.dumps({'current_sprint': 'SDPAT Sprint 6', 'issue_id': '90137', 'project_id': '90002', 'sprint_end_date': None, 'project_key': 'PfT', 'date_created': '3023-03-02T11:51:36.693000-05:00', 'in_backlog': False, 'sprint_backlog_history': [{'from': 'SDPAT Sprint 8', 'to': 'SDPAT Sprint 7', 'timestamp': '3023-03-02T11:51:44.815000'}, {'from': 'SDPAT Sprint 7', 'to': 'SDPAT Sprint 6', 'timestamp': '3023-03-02T11:52:07.298000'}], 'issue_type': 'Task', 'status_history': [{'from': 'To Do', 'to': 'In Progress', 'timestamp': '3023-03-02T11:51:48.476000'}, {'from': 'In Progress', 'to': 'In Testing', 'timestamp': '3023-03-02T11:51:53.684000'}, {'from': 'In Testing', 'to': 'REady for deployment', 'timestamp': '3023-03-02T11:52:16.529000'}], 'current_status': 'REady for deployment', 'sprint_start_date': None})
        
        # Puts an issue into the database using our put function.
        put_jira_issue(str(pid), str(issueID), json_data)

        # Ensures the item was placed in the table.
        assert jira_issues.item_count == (table_item_count + 1)

        # Puts a second issue into the database using our put function.
        put_jira_issue(str(pid), str(issueID2), json_data2)

        # Ensures the item was placed in the table.
        assert jira_issues.item_count == (table_item_count + 2)

        # Retrieves the list of issues from the table using our get function.
        retrieved_data = get_jira_issues_by_project(str(pid))

        # Checks that the length of the retrieved list of items is 2 (the expected amount since we put in 2 items).
        assert len(retrieved_data) == 2

        # Checks the retrieved list of items to see if the data lines up with the issues that were put into the table.
        assert retrieved_data[0]["project_ID"] == pid
        assert retrieved_data[0]["issue_ID"] == issueID
        assert retrieved_data[0]["JSON_data"]["current_sprint"] == "SDPAT Sprint 4"
        assert retrieved_data[1]["project_ID"] == pid
        assert retrieved_data[1]["issue_ID"] == issueID2
        assert retrieved_data[1]["JSON_data"]["current_sprint"] == "SDPAT Sprint 6"

        # Clears the inserted issue from the database.
        delete_jira_issue(pid, issueID)

        # Clears the inserted issue from the database.
        delete_jira_issue(pid, issueID2)

    # Tests getting all the Jira projects in the database.
    # Asserts that the projects retrieved from the database are the same as the ones put in.
    def test_get_all_jira_projects(self):
        # Gets the current table item count.
        table_item_count = jira_projects.item_count

        # Puts a project into the database using our put function.
        pid = "90002"
        json_data = json.dumps({'project_id': '90002', 'project_name': 'Project for Testing 1', 'project_key': 'PfT', 'date_created': '3023-03-02T11:02:54.656000'})
        put_jira_project(str(pid), json_data)

        # Ensures the item was placed in the table.
        assert jira_projects.item_count == (table_item_count + 1)

        # Puts a second project into the database using our put function.
        pid2 = "90003"
        json_data2 = json.dumps({'project_id': '90003', 'project_name': 'Project for Testing 2', 'project_key': 'PfT2', 'date_created': '3023-03-02T11:02:55.656000'})
        put_jira_project(str(pid2), json_data2)

        # Ensures the item was placed in the table.
        assert jira_projects.item_count == (table_item_count + 2)

        # Retrieves all of the Jira projects in the database.
        retrieved_data = get_all_jira_projects()

        # Checks that the retrieved projects are the same as the ones put into the tables.
        print(retrieved_data)
        print(type(retrieved_data))
        testing_projects = [{"pid": pid, "project_name": 'Project for Testing 1', "project_key": "PfT"}, {"pid": pid2, "project_name": 'Project for Testing 2', "project_key": "PfT2"}]

        for projectdata in testing_projects:
            found = False
            for project in retrieved_data:
                if projectdata["pid"] == project["project_id"]:
                    assert project["project_name"] == projectdata["project_name"]
                    assert project["project_key"] == projectdata["project_key"]
                    found = True
                    assert True         
            if (not found):
                assert False

        # Clears the inserted project from the database.
        delete_jira_project(pid)

        # Clears the inserted project from the database.
        delete_jira_project(pid2)

    # Tests deleting a Jira project from the database.
    # Asserts that an item was successfully deleted from the database by checking the item count of the table.
    def test_delete_jira_project(self):
        # Gets the current table item count.
        table_item_count = jira_projects.item_count

        # Puts a project into the database using our put function.
        pid = "90002"
        json_data = json.dumps({'project_id': '90002', 'project_name': 'Project for Testing 1', 'project_key': 'PfT', 'date_created': '3023-03-02T11:02:54.656000'})
        put_jira_project(str(pid), json_data)

        # Ensures the item was placed in the table.
        assert jira_projects.item_count == (table_item_count + 1)

        # Deletes the item from the table by id.
        delete_jira_project(pid)

        # Checks if the item was deleted from the table.
        assert jira_projects.item_count == table_item_count

    # Tests deleting a Jira issue from the database.
    # Asserts that an item was successfully deleted from the database by checking the item count of the table.
    def test_delete_jira_issue(self):
        # Gets the current table item count.
        table_item_count = jira_issues.item_count

        # Puts an issue into the database using our put function.
        pid = "90002"
        issueID = "90131"
        json_data = json.dumps({'current_sprint': 'SDPAT Sprint 4', 'issue_id': '90131', 'project_id': '90002', 'sprint_end_date': None, 'project_key': 'PfT', 'date_created': '3023-03-02T09:26:13.076000-05:00', 'in_backlog': False, 'sprint_backlog_history': [{'from': 'SDPAT Sprint 2', 'to': 'SDPAT Sprint 3', 'timestamp': '3023-03-02T09:26:27.033000'}, {'from': 'SDPAT Sprint 3', 'to': 'SDPAT Sprint 4', 'timestamp': '3023-03-02T09:26:32.159000'}], 'issue_type': 'Bug', 'status_history': [{'from': 'To Do', 'to': 'In Progress', 'timestamp': '3023-03-02T09:26:34.942000'}, {'from': 'In Progress', 'to': 'In Testing', 'timestamp': '3023-03-02T09:26:37.774000'}, {'from': 'In Testing', 'to': 'PO Review', 'timestamp': '3023-03-02T09:26:42.065000'}, {'from': 'PO Review', 'to': 'REady for deployment', 'timestamp': '3023-03-02T09:26:44.168000'}], 'current_status': 'REady for deployment', 'sprint_start_date': None})
        put_jira_issue(str(pid), str(issueID), json_data)

        # Ensures the item was placed in the table.
        assert jira_issues.item_count == (table_item_count + 1)

        # Deletes the item from the table by id.
        delete_jira_issue(pid, issueID)

        # Checks if the item was deleted from the table.
        assert jira_issues.item_count == table_item_count

    # Tests putting a Confluence page into the database.
    # Asserts that an item was successfully put into the database by checking that the tables item count increased by 1.
    def test_put_confluence_page(self):
        # Gets the current table item count.
        table_item_count = confluence_pages.item_count

        # Puts a page into the database using our put function.
        pid = "80042"
        pageID = "3567891"
        json_data = json.dumps({"page_id": "3567891", "project_id":"80042", "date_created":"2023-03-28T13:38:26.602Z", "title":"Test Page 1 for Confluence Project", "last_update":"2023-03-28T14:45:34.007Z", "updates_after_creation":2, "update_history":[ "2023-01-21T11:43:07.660700", "2023-02-22T12:44:33.530600", "2023-03-23T13:54:21.350105", "2023-04-24T14:12:43.230203", "2023-05-25T15:01:03.214001"]})
        put_confluence_page(str(pid), str(pageID), json_data)

        # Ensures the item was placed in the table.
        assert confluence_pages.item_count == (table_item_count + 1)

        # Gets the response for the item placed into the table via Boto3.
        response = confluence_pages.get_item(
            Key={
                'project_ID': pid,
                'page_ID': pageID
            }
        )

        # Clears the inserted page from the database.
        delete_confluence_page(pid, pageID)

        # Checks that the item retrieved from the table was the page put into the table via our put function.
        assert response["Item"]["project_ID"] == pid
        assert response["Item"]["page_ID"] == pageID

    # Tests getting a Confluence page from the database.
    # Asserts that an item was successfully put into the database and is successfully retrieved via our util function.
    def test_get_confluence_page(self):
        # Gets the current table item count.
        table_item_count = confluence_pages.item_count

        # Puts a page into the database using our put function.
        pid = "80042"
        pageID = "3567891"
        json_data = json.dumps({"page_id": "3567891", "project_id":"80042", "date_created":"2023-03-28T13:38:26.602Z", "title":"Test Page 1 for Confluence Project", "last_update":"2023-03-28T14:45:34.007Z", "updates_after_creation":2, "update_history":[ "2023-01-21T11:43:07.660700", "2023-02-22T12:44:33.530600", "2023-03-23T13:54:21.350105", "2023-04-24T14:12:43.230203", "2023-05-25T15:01:03.214001"]})
        put_confluence_page(str(pid), str(pageID), json_data)

        # Ensures the item was placed in the table.
        assert confluence_pages.item_count == (table_item_count + 1)

        # Grabs the Confluence page inserted into the database using our get function.
        response = get_confluence_page(pid, pageID)

        # Clears the inserted page from the database.
        delete_confluence_page(pid, pageID)

        # Checks that the item retrieved from the table was the page put into the table via our put function and grabbed via our get function.
        assert response["Item"]["project_ID"] == pid
        assert response["Item"]["page_ID"] == pageID
        assert response["Item"]["JSON_data"]["title"] == "Test Page 1 for Confluence Project"

    # Tests getting multiple Confluence pages from the database by project id.
    # Asserts that multiple items were successfully put into the database and are successfully retrieved via our util function.
    def test_get_confluence_pages_by_project(self):
        delete_confluence_page("80042", "6768315")

        # Gets the current table item count.
        table_item_count = confluence_pages.item_count

        # Puts a page into the database using our put function.
        pid = "80042"
        pageID = "3567891"
        json_data = json.dumps({"page_id": "3567891", "project_id":"80042", "date_created":"2023-03-28T13:38:26.602Z", "title":"Test Page 1 for Confluence Project", "last_update":"2023-03-28T14:45:34.007Z", "updates_after_creation":2, "update_history":[ "2023-01-21T11:43:07.660700", "2023-02-22T12:44:33.530600", "2023-03-23T13:54:21.350105", "2023-04-24T14:12:43.230203", "2023-05-25T15:01:03.214001"]})
        put_confluence_page(str(pid), str(pageID), json_data)

        # Ensures the item was placed in the table.
        assert confluence_pages.item_count == (table_item_count + 1)

        # Puts a second page into the database using our put function.
        pageID2 = "6768315"
        json_data2 = json.dumps({"page_id": "6768315", "project_id":"80059", "date_created":"2023-03-28T13:38:26.602Z", "title":"Test Page 2 for Confluence Project", "last_update":"2023-03-28T14:45:34.007Z", "updates_after_creation":2, "update_history":[ "2023-01-21T11:43:07.660700", "2023-02-22T12:44:33.530600", "2023-03-23T13:54:21.350105", "2023-04-24T14:12:43.230203", "2023-05-25T15:01:03.214001"]})
        put_confluence_page(str(pid), str(pageID2), json_data2)

        # Ensures the item was placed in the table.
        assert confluence_pages.item_count == (table_item_count + 2)

        # Grabs the Confluence page inserted into the database using our get function.
        response = get_confluence_pages_by_project(pid)

        # Clears the inserted pages from the database.
        delete_confluence_page(pid, pageID)
        delete_confluence_page(pid, pageID2)

        # Checks that the item retrieved from the table was the page put into the table via our put function and grabbed via our get function.
        assert response[0]["project_ID"] == pid
        assert response[0]["page_ID"] == pageID
        assert response[0]["JSON_data"]["title"] == "Test Page 1 for Confluence Project"

        # Checks that the other item retrieved from the table was the page put into the table via our put function and grabbed via our get function.
        assert response[1]["project_ID"] == pid
        assert response[1]["page_ID"] == pageID2
        assert response[1]["JSON_data"]["title"] == "Test Page 2 for Confluence Project"

    # Tests deleting a Confluence page from the database.
    # Asserts that an item was successfully deleted from the database by checking the item count of the table.
    def test_delete_confluence_page(self):
        # Gets the current table item count.
        table_item_count = confluence_pages.item_count

        # Puts a page into the database using our put function.
        pid = "80042"
        pageID = "3567891"
        json_data = json.dumps({"page_id": "3567891", "project_id":"80042", "date_created":"2023-03-28T13:38:26.602Z", "title":"Test Page 1 for Confluence Project", "last_update":"2023-03-28T14:45:34.007Z", "updates_after_creation":2, "update_history":[ "2023-01-21T11:43:07.660700", "2023-02-22T12:44:33.530600", "2023-03-23T13:54:21.350105", "2023-04-24T14:12:43.230203", "2023-05-25T15:01:03.214001"]})
        put_confluence_page(str(pid), str(pageID), json_data)

        # Ensures the item was placed in the table.
        assert confluence_pages.item_count == (table_item_count + 1)

        # Deletes the item from the table by id.
        delete_confluence_page(pid, pageID)

        # Checks if the item was deleted from the table.
        assert confluence_pages.item_count == table_item_count