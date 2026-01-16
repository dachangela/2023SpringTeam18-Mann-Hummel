import pytest
import json
import sys
sys.path.append('..')
from objects import Issue as i
from objects import Project as p
from objects import Page as pa

# Testing file for Issue and projects
# Using pytest 7.2.1

# Tests for the Issue object
# Coverage of 94%
class TestIssue:

    # Test case for creating an issue
    def test_create_issue(self):
        sample_issue = {"issue_ID":"10131","project_ID":"10002","JSON_data":{"current_sprint":"SDPAT Sprint 4","issue_ID":"10131","project_ID":"10002","sprint_end_date":"None","project_key":"SDPAT","date_created":"2023-03-02T09:26:13.076000-05:00","in_backlog":False,"sprint_backlog_history":[{"from":"SDPAT Sprint 2","to":"SDPAT Sprint 3","timestamp":"2023-03-02T09:26:27.033000"},{"from":"SDPAT Sprint 3","to":"SDPAT Sprint 4","timestamp":"2023-03-02T09:26:32.159000"}],"issue_type":"Bug","status_history":[{"from":"To Do","to":"In Progress","timestamp":"2023-03-02T09:26:34.942000"},{"from":"In Progress","to":"In Testing","timestamp":"2023-03-02T09:26:37.774000"},{"from":"In Testing","to":"PO Review","timestamp":"2023-03-02T09:26:42.065000"},{"from":"PO Review","to":"REady for deployment","timestamp":"2023-03-02T09:26:44.168000"}],"current_status":"REady for deployment","sprint_start_date":"None"}}
        test_issue = i.Issue(sample_issue)
        
        assert (sample_issue['issue_ID'], sample_issue['project_ID'], sample_issue["JSON_data"]['project_key'], sample_issue["JSON_data"]['sprint_backlog_history'][0]) == (test_issue.issue_id, test_issue.project_id, test_issue.project_key, test_issue.sprint_backlog_history[0])

# Tests for the Project object
# Coverage of 92%
class TestProject:
    
    # Test case for creating a project with no issues
    def test_create_project(self):
        sample_project = {"Item":{"project_ID":"10018", "JSON_data":{ "project_ID":"10018", "project_name":"Test Project 1", "project_key":"TP1", "date_created":"2023-03-02T11:02:54.656000"}}}
        test_project = p.Project(sample_project)
        
        assert (sample_project["Item"]['project_ID'], sample_project["Item"]["JSON_data"]['project_name'], sample_project["Item"]["JSON_data"]['project_key'], None) == (test_project.project_id, test_project.project_name, test_project.project_key, test_project.issues)

    # Test case for creating a project with issues
    def test_create_complete_project(self):
        sample_project = {"Item":{"project_ID":"10018", "JSON_data":{ "project_ID":"10018", "project_name":"Test Project 1", "project_key":"TP1", "date_created":"2023-03-02T11:02:54.656000"}}}
        sample_issue_1 = i.Issue({"issue_ID":"10131","project_ID":"10018","JSON_data":{"current_sprint":"SDPAT Sprint 4","issue_ID":"10131","project_ID":"10018","sprint_end_date":"None","project_key":"SDPAT","date_created":"2023-03-02T09:26:13.076000-05:00","in_backlog":False,"sprint_backlog_history":[{"from":"SDPAT Sprint 2","to":"SDPAT Sprint 3","timestamp":"2023-03-02T09:26:27.033000"},{"from":"SDPAT Sprint 3","to":"SDPAT Sprint 4","timestamp":"2023-03-02T09:26:32.159000"}],"issue_type":"Bug","status_history":[{"from":"To Do","to":"In Progress","timestamp":"2023-03-02T09:26:34.942000"},{"from":"In Progress","to":"In Testing","timestamp":"2023-03-02T09:26:37.774000"},{"from":"In Testing","to":"PO Review","timestamp":"2023-03-02T09:26:42.065000"},{"from":"PO Review","to":"REady for deployment","timestamp":"2023-03-02T09:26:44.168000"}],"current_status":"REady for deployment","sprint_start_date":"None"}})
        sample_issue_2 = i.Issue({"issue_ID":"10132","project_ID":"10018","JSON_data":{"current_sprint":"SDPAT Sprint 4","issue_ID":"10132","project_ID":"10018","sprint_end_date":"None","project_key":"SDPAT","date_created":"2023-03-02T09:26:13.076000-05:00","in_backlog":False,"sprint_backlog_history":[{"from":"SDPAT Sprint 2","to":"SDPAT Sprint 3","timestamp":"2023-03-02T09:26:27.033000"},{"from":"SDPAT Sprint 3","to":"SDPAT Sprint 4","timestamp":"2023-03-02T09:26:32.159000"}],"issue_type":"Bug","status_history":[{"from":"To Do","to":"In Progress","timestamp":"2023-03-02T09:26:34.942000"},{"from":"In Progress","to":"In Testing","timestamp":"2023-03-02T09:26:37.774000"},{"from":"In Testing","to":"PO Review","timestamp":"2023-03-02T09:26:42.065000"},{"from":"PO Review","to":"REady for deployment","timestamp":"2023-03-02T09:26:44.168000"}],"current_status":"REady for deployment","sprint_start_date":"None"}})
        sample_project_issues = [sample_issue_1, sample_issue_2]
        
        test_project = p.Project(sample_project)
        test_project.set_issues(sample_project_issues)

        assert(sample_project["Item"]['project_ID'], sample_issue_1.issue_id, sample_issue_2.issue_id) == (test_project.project_id, test_project.issues[0].issue_id, test_project.issues[1].issue_id)

# Tests for the Page object
# Coverage of 92%
class TestPage:

    # Test case for creating a page
    def test_create_page(self):
        sample_page = {"page_id":"6422529","project_id":"10042","date_created":"2023-03-28T13:38:26.602Z","title":"Test Page 1 for Confluence Project","last_update":"2023-03-28T14:45:34.007Z","updates_after_creation":2,"update_history":["2023-01-21T11:43:07.660700","2023-02-22T12:44:33.530600","2023-03-23T13:54:21.350105","2023-04-24T14:12:43.230203","2023-05-25T15:01:03.214001"   ]}
        test_page = pa.Page(sample_page)

        assert (sample_page['page_id'], sample_page['project_id'], sample_page['date_created'], sample_page['title'], sample_page['update_history'][0]) == (test_page.page_id, test_page.project_id, test_page.date_created, test_page.title, test_page.update_history[0])