import json
import os
from dateutil import parser
import sys
sys.path.append("..")
from database.db_util import *
from api_backend.jira_stat_generation import *
from api_backend.objects.Issue import *

class TestClass:

    def test_generate_jira_stats(self):

        # Puts a project into the database.
        pid = "99999"
        json_data = json.dumps({'project_id': '99999', 'project_name': 'Test Project 1', 'project_key': 'TP1', 'date_created': '3023-03-02T11:02:54.656000'})
        put_jira_project(str(pid), json_data)

        # Puts an issue into the database using our put function (Bug that is completed successfully and is not in the backlog).
        issueID = "90131"
        json_data = json.dumps({'current_sprint': 'SDPAT Sprint 4', 'issue_id': '90131', 'project_id': '99999', 'sprint_end_date': None, 'project_key': 'SDPAT', 'date_created': '3023-03-02T09:26:13.076000-05:00', 'in_backlog': False, 'sprint_backlog_history': [], 'issue_type': 'Bug', 'status_history': [{'from': 'To Do', 'to': 'In Progress', 'timestamp': '3023-03-02T09:26:34.942000'}, {'from': 'In Progress', 'to': 'In Testing', 'timestamp': '3023-03-02T09:26:37.774000'}, {'from': 'In Testing', 'to': 'PO Review', 'timestamp': '3023-03-02T09:26:42.065000'}, {'from': 'PO Review', 'to': 'Done', 'timestamp': '3023-03-02T09:26:44.168000'}], 'current_status': 'Done', 'sprint_start_date': None})
        put_jira_issue(str(pid), str(issueID), json_data)

        # Puts an issue into the database using our put function (Task that is not completed successfully and is in the backlog).
        issueID2 = "90132"
        json_data2 = json.dumps({'current_sprint': 'Backlog', 'issue_id': '90132', 'project_id': '99999', 'sprint_end_date': None, 'project_key': 'SDPAT', 'date_created': '3023-03-03T09:26:13.076000-05:00', 'in_backlog': True, 'sprint_backlog_history': [{'from': 'SDPAT Sprint 2', 'to': 'Backlog', 'timestamp': '3023-03-03T10:26:27.033000'}], 'issue_type': 'Task', 'status_history': [{'from': 'To Do', 'to': 'In Progress', 'timestamp': '3023-03-03T09:26:34.942000'}, {'from': 'In Progress', 'to': 'Ready for QA', 'timestamp': '3023-03-03T09:26:37.774000'}, {'from': 'Ready for QA', 'to': 'In Testing', 'timestamp': '3023-03-03T09:26:42.065000'}], 'current_status': 'In Testing', 'sprint_start_date': None})

        put_jira_issue(str(pid), str(issueID2), json_data2)

        # Puts an issue into the database using our put function (Bug that is not completed successfully and has moved from PO Review back to In Progress, triggering the "Issue moved back" event).
        issueID3 = "90133"
        json_data3 = json.dumps({'current_sprint': 'SDPAT Sprint 4', 'issue_id': '90133', 'project_id': '99999', 'sprint_end_date': None, 'project_key': 'SDPAT', 'date_created': '3023-03-04T09:26:13.076000-05:00', 'in_backlog': False, 'sprint_backlog_history': [{'from': 'SDPAT Sprint 2', 'to': 'Backlog', 'timestamp': '3023-03-04T09:26:27.033000'}, {'from': 'Backlog', 'to': 'SDPAT Sprint 4', 'timestamp': '3023-03-04T09:26:32.159000'}], 'issue_type': 'Bug', 'status_history': [{'from': 'To Do', 'to': 'In Progress', 'timestamp': '3023-03-04T09:26:34.942000'}, {'from': 'In Progress', 'to': 'In Testing', 'timestamp': '3023-03-04T09:26:37.774000'}, {'from': 'In Testing', 'to': 'PO Review', 'timestamp': '3023-03-04T09:26:42.065000'}, {'from': 'PO Review', 'to': 'In Progress', 'timestamp': '3023-03-04T09:26:44.168000'}], 'current_status': 'In Progress', 'sprint_start_date': None})
        put_jira_issue(str(pid), str(issueID3), json_data3)

        # Puts an issue into the database using our put function (Story that is not completed successfully and has moved from Ready for QA back to In Progress, triggering the "Issue moved back" event).
        issueID4 = "90134"
        json_data4 = json.dumps({'current_sprint': 'SDPAT Sprint 4', 'issue_id': '90134', 'project_id': '99999', 'sprint_end_date': None, 'project_key': 'SDPAT', 'date_created': '3023-03-05T09:26:13.076000-05:00', 'in_backlog': False, 'sprint_backlog_history': [], 'issue_type': 'Story', 'status_history': [{'from': 'To Do', 'to': 'In Progress', 'timestamp': '3023-03-05T09:26:34.942000'}, {'from': 'In Progress', 'to': 'In Testing', 'timestamp': '3023-03-05T09:26:37.774000'}, {'from': 'In Testing', 'to': 'PO Review', 'timestamp': '3023-03-05T09:26:42.065000'}, {'from': 'PO Review', 'to': 'Ready for QA', 'timestamp': '3023-03-05T09:26:44.168000'}, {'from': 'Ready for QA', 'to': 'In Progress', 'timestamp': '3023-03-05T09:26:44.172000'}], 'current_status': 'In Progress', 'sprint_start_date': None})
        put_jira_issue(str(pid), str(issueID4), json_data4)

        # Puts an issue into the database using our put function (Task that is completed successfully and is not in the backlog).
        issueID5 = "90135"
        json_data5 = json.dumps({'current_sprint': 'SDPAT Sprint 4', 'issue_id': '90135', 'project_id': '99999', 'sprint_end_date': None, 'project_key': 'SDPAT', 'date_created': '3023-03-06T09:26:13.076000-05:00', 'in_backlog': False, 'sprint_backlog_history': [], 'issue_type': 'Task', 'status_history': [{'from': 'To Do', 'to': 'In Progress', 'timestamp': '3023-03-06T09:26:34.942000'}, {'from': 'In Progress', 'to': 'In Testing', 'timestamp': '3023-03-06T09:26:37.774000'}, {'from': 'In Testing', 'to': 'PO Review', 'timestamp': '3023-03-06T09:26:42.065000'}, {'from': 'PO Review', 'to': 'Ready for QA', 'timestamp': '3023-03-06T09:26:44.168000'}, {'from': 'Ready for QA', 'to': 'Done', 'timestamp': '3023-03-06T09:26:44.172000'}], 'current_status': 'Done', 'sprint_start_date': None})
        put_jira_issue(str(pid), str(issueID5), json_data5)

        # Puts an issue into the database using our put function (Story that is completed successfully and is not in the backlog).
        issueID6 = "90136"
        json_data6 = json.dumps({'current_sprint': 'SDPAT Sprint 4', 'issue_id': '90136', 'project_id': '99999', 'sprint_end_date': None, 'project_key': 'SDPAT', 'date_created': '3023-03-07T09:26:13.076000-05:00', 'in_backlog': False, 'sprint_backlog_history': [{'from': 'SDPAT Sprint 2', 'to': 'Backlog', 'timestamp': '3023-03-07T09:26:27.033000'}, {'from': 'Backlog', 'to': 'SDPAT Sprint 4', 'timestamp': '3023-03-07T09:26:32.159000'}], 'issue_type': 'Story', 'status_history': [{'from': 'To Do', 'to': 'In Progress', 'timestamp': '3023-03-07T09:26:34.942000'}, {'from': 'In Progress', 'to': 'In Testing', 'timestamp': '3023-03-07T09:26:37.774000'}, {'from': 'In Testing', 'to': 'PO Review', 'timestamp': '3023-03-07T09:26:42.065000'}, {'from': 'PO Review', 'to': 'Ready for QA', 'timestamp': '3023-03-07T09:26:44.168000'}, {'from': 'Ready for QA', 'to': 'Done', 'timestamp': '3023-03-07T09:26:44.172000'}], 'current_status': 'Done', 'sprint_start_date': None})
        put_jira_issue(str(pid), str(issueID6), json_data6)

        # Puts an issue into the database using our put function (Bug that is completed successfully and has backlog data that is before the start date).
        issueID7 = "90137"
        json_data7 = json.dumps({'current_sprint': 'SDPAT Sprint 4', 'issue_id': '90137', 'project_id': '99999', 'sprint_end_date': None, 'project_key': 'SDPAT', 'date_created': '3023-03-01T09:26:13.076000-05:00', 'in_backlog': False, 'sprint_backlog_history': [{'from': 'SDPAT Sprint 2', 'to': 'Backlog', 'timestamp': '3023-03-01T09:26:27.033000'}, {'from': 'Backlog', 'to': 'SDPAT Sprint 4', 'timestamp': '3023-03-01T09:26:32.159000'}], 'issue_type': 'Story', 'status_history': [{'from': 'To Do', 'to': 'In Progress', 'timestamp': '3023-03-01T09:26:34.942000'}, {'from': 'In Progress', 'to': 'In Testing', 'timestamp': '3023-03-02T09:26:37.774000'}, {'from': 'In Testing', 'to': 'PO Review', 'timestamp': '3023-03-03T09:26:42.065000'}, {'from': 'PO Review', 'to': 'Ready for QA', 'timestamp': '3023-03-04T09:26:44.168000'}, {'from': 'Ready for QA', 'to': 'Done', 'timestamp': '3023-03-05T09:26:44.172000'}], 'current_status': 'Done', 'sprint_start_date': None})
        put_jira_issue(str(pid), str(issueID7), json_data7)

        # Puts an issue into the database using our put function (Story that is completed successfully and has backlog data that is after the end date).
        issueID8 = "90138"
        json_data8 = json.dumps({'current_sprint': 'SDPAT Sprint 4', 'issue_id': '90138', 'project_id': '99999', 'sprint_end_date': None, 'project_key': 'SDPAT', 'date_created': '3023-03-05T09:26:13.076000-05:00', 'in_backlog': False, 'sprint_backlog_history': [{'from': 'SDPAT Sprint 2', 'to': 'Backlog', 'timestamp': '3023-03-08T09:26:27.033000'}, {'from': 'Backlog', 'to': 'SDPAT Sprint 4', 'timestamp': '3023-03-08T09:26:32.159000'}], 'issue_type': 'Story', 'status_history': [{'from': 'To Do', 'to': 'In Progress', 'timestamp': '3023-03-05T09:26:34.942000'}, {'from': 'In Progress', 'to': 'In Testing', 'timestamp': '3023-03-06T09:26:37.774000'}, {'from': 'In Testing', 'to': 'PO Review', 'timestamp': '3023-03-07T09:26:42.065000'}, {'from': 'PO Review', 'to': 'Ready for QA', 'timestamp': '3023-03-08T09:26:44.168000'}, {'from': 'Ready for QA', 'to': 'Done', 'timestamp': '3023-03-09T09:26:44.172000'}], 'current_status': 'Done', 'sprint_start_date': None})
        put_jira_issue(str(pid), str(issueID8), json_data8)

        # Puts an issue into the database using our put function (Task that is completed successfully and is not in the backlog).
        issueID9 = "90139"
        json_data9 = json.dumps({'current_sprint': 'SDPAT Sprint 4', 'issue_id': '90139', 'project_id': '99999', 'sprint_end_date': '3023-03-06T02:53.656000-05:00', 'project_key': 'SDPAT', 'date_created': '3023-03-05T09:26:13.076000-05:00', 'in_backlog': False, 'sprint_backlog_history': [], 'issue_type': 'Bug', 'status_history': [{'from': 'To Do', 'to': 'In Progress', 'timestamp': '3023-03-05T09:26:34.942000'}, {'from': 'In Progress', 'to': 'In Testing', 'timestamp': '3023-03-06T09:26:37.774000'}, {'from': 'In Testing', 'to': 'PO Review', 'timestamp': '3023-03-07T01:26:42.065000'}], 'current_status': 'PO Review', 'sprint_start_date': '3023-03-03T02:53.656000'})
        put_jira_issue(str(pid), str(issueID9), json_data9)

        # Puts an issue into the database using our put function (Task that is not completed successfully and is not in the backlog).
        issueID10 = "90140"
        json_data10 = json.dumps({'current_sprint': 'SDPAT Sprint 4', 'issue_id': '90140', 'project_id': '99999', 'sprint_end_date': None, 'project_key': 'SDPAT', 'date_created': '3023-03-05T09:26:13.076000-05:00', 'in_backlog': False, 'sprint_backlog_history': [{'from': 'SDPAT Sprint 2', 'to': 'Backlog', 'timestamp': '3023-03-05T09:26:27.033000'}, {'from': 'Backlog', 'to': 'SDPAT Sprint 4', 'timestamp': '3023-03-05T09:26:32.159000'}], 'issue_type': 'Task', 'status_history': [{'from': 'To Do', 'to': 'In Progress', 'timestamp': '3023-03-05T09:26:34.942000'}, {'from': 'In Progress', 'to': 'In Testing', 'timestamp': '3023-03-05T09:26:37.774000'}, {'from': 'In Testing', 'to': 'PO Review', 'timestamp': '3023-03-05T09:26:42.065000'}, {'from': 'PO Review', 'to': 'Ready for QA', 'timestamp': '3023-03-05T09:26:44.168000'}], 'current_status': 'Ready for QA', 'sprint_start_date': None})
        put_jira_issue(str(pid), str(issueID10), json_data10)

        # Retrieving the issues and ensuring that they're the ones we expect.
        retrieved_issues = get_jira_issues_by_project(pid)

        # Validating issue #1
        assert retrieved_issues[0]["issue_ID"] == issueID
        assert retrieved_issues[0]["project_ID"] == pid
        assert retrieved_issues[0]["JSON_data"]["project_key"] == "SDPAT"

        # Validating issue #2
        assert retrieved_issues[1]["issue_ID"] == issueID2
        assert retrieved_issues[1]["project_ID"] == pid
        assert retrieved_issues[1]["JSON_data"]["project_key"] == "SDPAT"

        # Validating issue #3
        assert retrieved_issues[2]["issue_ID"] == issueID3
        assert retrieved_issues[2]["project_ID"] == pid
        assert retrieved_issues[2]["JSON_data"]["project_key"] == "SDPAT"

        # Validating issue #4
        assert retrieved_issues[3]["issue_ID"] == issueID4
        assert retrieved_issues[3]["project_ID"] == pid
        assert retrieved_issues[3]["JSON_data"]["project_key"] == "SDPAT"

        # Validating issue #5
        assert retrieved_issues[4]["issue_ID"] == issueID5
        assert retrieved_issues[4]["project_ID"] == pid
        assert retrieved_issues[4]["JSON_data"]["project_key"] == "SDPAT"

        # Validating issue #6
        assert retrieved_issues[5]["issue_ID"] == issueID6
        assert retrieved_issues[5]["project_ID"] == pid
        assert retrieved_issues[5]["JSON_data"]["project_key"] == "SDPAT"

        # Validating issue #7
        assert retrieved_issues[6]["issue_ID"] == issueID7
        assert retrieved_issues[6]["project_ID"] == pid
        assert retrieved_issues[6]["JSON_data"]["project_key"] == "SDPAT"

        # Validating issue #8
        assert retrieved_issues[7]["issue_ID"] == issueID8
        assert retrieved_issues[7]["project_ID"] == pid
        assert retrieved_issues[7]["JSON_data"]["project_key"] == "SDPAT"

        # Validating issue #9
        assert retrieved_issues[8]["issue_ID"] == issueID9
        assert retrieved_issues[8]["project_ID"] == pid
        assert retrieved_issues[8]["JSON_data"]["project_key"] == "SDPAT"

        # Validating issue #10
        assert retrieved_issues[9]["issue_ID"] == issueID10
        assert retrieved_issues[9]["project_ID"] == pid
        assert retrieved_issues[9]["JSON_data"]["project_key"] == "SDPAT"

        # Retrieving the project to produce a start date for generate_jira_stats.
        retrieved_project = get_jira_project(pid)
        start_date = retrieved_project["Item"]["JSON_data"]["date_created"]
        assert '3023-03-02T11:02:54.656000' == start_date

        # Creating an end date for generate_jira_stats.
        end_date = '3023-03-07T11:02:54.656000'

        # Calling generate_jira_stats with the start date and end date as well as the project id from above.
        response = generate_jira_stats(pid, start_date, end_date)

        # Response is in a valid json format but this cannot be easily indexed since its a json string, use json.loads to make it a dictionary instead for validation.
        responseLoads = json.loads(response)

        # Removes our issues before processing the data so that the database is cleared of testing data.
        delete_jira_issue("99999", "90131")
        delete_jira_issue("99999", "90132")
        delete_jira_issue("99999", "90133")
        delete_jira_issue("99999", "90134")
        delete_jira_issue("99999", "90135")
        delete_jira_issue("99999", "90136")
        delete_jira_issue("99999", "90137")
        delete_jira_issue("99999", "90138")
        delete_jira_issue("99999", "90139")
        delete_jira_issue("99999", "90140")
        delete_jira_project("99999")

        #########################################################################################
        #                       Checks for issues completed successfully.                       #
        #########################################################################################

        # Assertions made to check that the issues completed successfully is working as expected.
        # Day 1 should have 1 issue completed successfully.
        # Day 2 should have 0 issues completed successfully.
        # Day 3 should have 0 issues completed successfully.
        # Day 4 should have 1 issue completed successfully.
        # Day 5 should have 1 issue completed successfully.
        # Day 6 should have 1 issue completed successfully.
        assert responseLoads["issues_completed_successfully"][0]["value"] == 1
        assert responseLoads["issues_completed_successfully"][1]["value"] == 0
        assert responseLoads["issues_completed_successfully"][2]["value"] == 0
        assert responseLoads["issues_completed_successfully"][3]["value"] == 1
        assert responseLoads["issues_completed_successfully"][4]["value"] == 1
        assert responseLoads["issues_completed_successfully"][5]["value"] == 1

        #########################################################################################
        #                             Checks for issues moved back.                             #
        #########################################################################################

        # Assertions made for Day 1 to check for the correct amount of issues moved back.
        # Should be 0 for every field.
        assert responseLoads["issues_moved_back"][0]["misunderstood"] == 0
        assert responseLoads["issues_moved_back"][0]["implementation_failure"] == 0
        assert responseLoads["issues_moved_back"][0]["other"] == 0
        assert responseLoads["issues_moved_back"][0]["total"] == 0

        # Assertions made for Day 2 to check for the correct amount of issues moved back.
        # Should be 0 for every field.
        assert responseLoads["issues_moved_back"][1]["misunderstood"] == 0
        assert responseLoads["issues_moved_back"][1]["implementation_failure"] == 0
        assert responseLoads["issues_moved_back"][1]["other"] == 0
        assert responseLoads["issues_moved_back"][1]["total"] == 0

        # Assertions made for Day 3 to check for the correct amount of issues moved back.
        # Should be 2 for misunderstood and total and 0 for the rest.
        assert responseLoads["issues_moved_back"][2]["misunderstood"] == 2
        assert responseLoads["issues_moved_back"][2]["implementation_failure"] == 0
        assert responseLoads["issues_moved_back"][2]["other"] == 0
        assert responseLoads["issues_moved_back"][2]["total"] == 2

        # Assertions made for Day 4 to check for the correct amount of issues moved back.
        # Should be 1 for implementation_failure, 2 for misunderstood, 3 for total and 0 for the rest.
        assert responseLoads["issues_moved_back"][3]["misunderstood"] == 2
        assert responseLoads["issues_moved_back"][3]["implementation_failure"] == 1
        assert responseLoads["issues_moved_back"][3]["other"] == 0
        assert responseLoads["issues_moved_back"][3]["total"] == 3

        # Assertions made for Day 5 to check for the correct amount of issues moved back.
        # Should be 1 for misunderstood and total and 0 for the rest.
        assert responseLoads["issues_moved_back"][4]["misunderstood"] == 1
        assert responseLoads["issues_moved_back"][4]["implementation_failure"] == 0
        assert responseLoads["issues_moved_back"][4]["other"] == 0
        assert responseLoads["issues_moved_back"][4]["total"] == 1

        # Assertions made for Day 6 to check for the correct amount of issues moved back.
        # Should be 1 for misunderstood and total and 0 for the rest.
        assert responseLoads["issues_moved_back"][5]["misunderstood"] == 1
        assert responseLoads["issues_moved_back"][5]["implementation_failure"] == 0
        assert responseLoads["issues_moved_back"][5]["other"] == 0
        assert responseLoads["issues_moved_back"][5]["total"] == 1

        #########################################################################################
        #                       Checks for issues moved into the backlog.                       #
        #########################################################################################

        # Assertions made for Day 1 to check for the correct amount of issues moved into backlog.
        # Should be 0 for every field.
        assert responseLoads["issues_in_backlog"][0]["tasks"] == 0
        assert responseLoads["issues_in_backlog"][0]["bugs"] == 0
        assert responseLoads["issues_in_backlog"][0]["story"] == 0
        assert responseLoads["issues_in_backlog"][0]["total"] == 0

        # Assertions made for Day 2 to check for the correct amount of issues moved into backlog.
        # Should be 1 for tasks and total and 0 for the rest.
        assert responseLoads["issues_in_backlog"][1]["tasks"] == 1
        assert responseLoads["issues_in_backlog"][1]["bugs"] == 0
        assert responseLoads["issues_in_backlog"][1]["story"] == 0
        assert responseLoads["issues_in_backlog"][1]["total"] == 1

        # Assertions made for Day 3 to check for the correct amount of issues moved into backlog.
        # Should be 1 for bugs and total and 0 for the rest.
        assert responseLoads["issues_in_backlog"][2]["tasks"] == 0
        assert responseLoads["issues_in_backlog"][2]["bugs"] == 1
        assert responseLoads["issues_in_backlog"][2]["story"] == 0
        assert responseLoads["issues_in_backlog"][2]["total"] == 1

        # Assertions made for Day 4 to check for the correct amount of issues moved into backlog.
        # Should be 1 for tasks and total and 0 for the rest.
        assert responseLoads["issues_in_backlog"][3]["tasks"] == 1
        assert responseLoads["issues_in_backlog"][3]["bugs"] == 0
        assert responseLoads["issues_in_backlog"][3]["story"] == 0
        assert responseLoads["issues_in_backlog"][3]["total"] == 1

        # Assertions made for Day 5 to check for the correct amount of issues moved into backlog.
        # Should be 0 for every field.
        assert responseLoads["issues_in_backlog"][4]["tasks"] == 0
        assert responseLoads["issues_in_backlog"][4]["bugs"] == 0
        assert responseLoads["issues_in_backlog"][4]["story"] == 0
        assert responseLoads["issues_in_backlog"][4]["total"] == 0

        # Assertions made for Day 6 to check for the correct amount of issues moved into backlog.
        # Should be 1 for story and total and 0 for the rest.
        assert responseLoads["issues_in_backlog"][5]["tasks"] == 0
        assert responseLoads["issues_in_backlog"][5]["bugs"] == 0
        assert responseLoads["issues_in_backlog"][5]["story"] == 1
        assert responseLoads["issues_in_backlog"][5]["total"] == 1

        #########################################################################################
        #                      Checks for issues moved out of the backlog.                      #
        #########################################################################################

        # Assertions made for Day 1 to check for the correct amount of issues moved out of the backlog.
        # Should be 0 for every field.
        assert responseLoads["issues_out_of_backlog"][0]["tasks"] == 0
        assert responseLoads["issues_out_of_backlog"][0]["bugs"] == 0
        assert responseLoads["issues_out_of_backlog"][0]["story"] == 0
        assert responseLoads["issues_out_of_backlog"][0]["total"] == 0

        # Assertions made for Day 2 to check for the correct amount of issues moved out of the backlog.
        # Should be 0 for every field.
        assert responseLoads["issues_out_of_backlog"][1]["tasks"] == 0
        assert responseLoads["issues_out_of_backlog"][1]["bugs"] == 0
        assert responseLoads["issues_out_of_backlog"][1]["story"] == 0
        assert responseLoads["issues_out_of_backlog"][1]["total"] == 0

        # Assertions made for Day 3 to check for the correct amount of issues moved out of the backlog.
        # Should be 1 for bugs and total and 0 for the rest.
        assert responseLoads["issues_out_of_backlog"][2]["tasks"] == 0
        assert responseLoads["issues_out_of_backlog"][2]["bugs"] == 1
        assert responseLoads["issues_out_of_backlog"][2]["story"] == 0
        assert responseLoads["issues_out_of_backlog"][2]["total"] == 1

        # Assertions made for Day 4 to check for the correct amount of issues moved out of the backlog.
        # Should be 1 for tasks and total and 0 for the rest.
        assert responseLoads["issues_out_of_backlog"][3]["tasks"] == 1
        assert responseLoads["issues_out_of_backlog"][3]["bugs"] == 0
        assert responseLoads["issues_out_of_backlog"][3]["story"] == 0
        assert responseLoads["issues_out_of_backlog"][3]["total"] == 1

        # Assertions made for Day 5 to check for the correct amount of issues moved out of the backlog.
        # Should be 0 for every field.
        assert responseLoads["issues_out_of_backlog"][4]["tasks"] == 0
        assert responseLoads["issues_out_of_backlog"][4]["bugs"] == 0
        assert responseLoads["issues_out_of_backlog"][4]["story"] == 0
        assert responseLoads["issues_out_of_backlog"][4]["total"] == 0

        # Assertions made for Day 6 to check for the correct amount of issues moved out of the backlog.
        # Should be 1 for story and total and 0 for the rest.
        assert responseLoads["issues_out_of_backlog"][5]["tasks"] == 0
        assert responseLoads["issues_out_of_backlog"][5]["bugs"] == 0
        assert responseLoads["issues_out_of_backlog"][5]["story"] == 1
        assert responseLoads["issues_out_of_backlog"][5]["total"] == 1

        #########################################################################################
        #                            Checks for fullview statistics.                            #
        #########################################################################################

        # Assertions for testing the "fullview" statistics.
        # There should be 8 total issues within the given time frame.
        # There should be one average day that tasks are overdue.
        # There should be 4 issues completed successfully.
        # There should be 2 issues out of backlog
        # There should be 3 issues in backlog.
        assert responseLoads["fullview"]["average_days_task_overdue"] == 1
        assert responseLoads["fullview"]["total_issues"] == 10
        assert responseLoads["fullview"]["issues_completed_successfully"] == 4
        assert (responseLoads["fullview"]["issues_out_of_backlog"]["tasks"] + responseLoads["fullview"]["issues_out_of_backlog"]["bugs"] + responseLoads["fullview"]["issues_out_of_backlog"]["story"]) == 3
        assert (responseLoads["fullview"]["issues_in_backlog"]["tasks"] + responseLoads["fullview"]["issues_in_backlog"]["bugs"] + responseLoads["fullview"]["issues_in_backlog"]["story"]) == 4
