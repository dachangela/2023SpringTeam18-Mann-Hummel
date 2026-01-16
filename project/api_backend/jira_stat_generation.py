import json
from dateutil import parser
import datetime
import sys
sys.path.append("..")
from api_backend.objects.Project import *
from api_backend.objects.Issue import *
from database.db_util import *
from statistics import mean


# Function to generate Jira statistics
# Takes in a project ID as a parameter
# Returns JSON of aggregated statistics
def generate_jira_stats(project_id, start_date, end_date):
    # Create Project object
    project_json = get_jira_project(project_id)
    print(project_json)
    jira_project = Project(project_json)

    # Create Issue objects and initialize them in the Project object
    issue_json = get_jira_issues_by_project(project_id)
    issue_list = []
    for i in issue_json:
        issue_list.append(Issue(i))
    jira_project.set_issues(issue_list)

    # Format date time objects
    iso_start_date = parser.parse(start_date)
    iso_end_date = parser.parse(end_date)

    # Find the total amount of days in the requested window
    duration = iso_end_date - iso_start_date
    duration_in_s = duration.total_seconds()
    days  = duration.days
    total_days  = divmod(duration_in_s, 86400)[0]

    # Convert total_days from a float to an integer
    total_days = int(total_days) + 1

    # Error checking
    # Check if start date is before project creation date
    if str(iso_start_date)[:10] < str(jira_project.date_created)[:10]:
        raise ValueError("Statistics cannot be generated before project creation date.")
    # Check if end date is before start date
    if str(iso_end_date)[:10] < str(iso_start_date)[:10]:
        raise ValueError("End date cannot be before start date.")

    # Generate final JSON
    response_json = {}

    # Generate issues completed successfully by date
    response_json['issues_completed_successfully'] = gen_issues_completed_successfully(issue_list, iso_start_date, iso_end_date, total_days)

    # Generate issues moved back by date
    response_json['issues_moved_back'] = gen_issues_moved_back(issue_list, iso_start_date, iso_end_date, total_days)

    # Generate issues out of backlog by date
    response_json['issues_out_of_backlog'] = gen_issues_out_of_backlog(issue_list, iso_start_date, iso_end_date, total_days)

    # Generate issues in backlog by date
    response_json['issues_in_backlog'] = gen_issues_in_backlog(issue_list, iso_start_date, iso_end_date, total_days)

    # Generate overall backlog issues by date
    response_json['overall_backlog_issues'] = gen_overall_backlog_issues(issue_list, iso_start_date, iso_end_date, total_days)
    
    # Generate fullview stats for the project
    response_json['fullview'] = gen_fullview_stats(jira_project, iso_start_date, iso_end_date, response_json)

    return json.dumps(response_json)


# Generates issues_completed_successfully for every date
def gen_issues_completed_successfully(issues, start_date, end_date, total_days):
    # Set number of issues completed successfully
    issues_completed_successfully = []
    # Check if Issue is completed on the given date
    for i in range(0, total_days):
        date = start_date + datetime.timedelta(days=i)
        data_by_date = {'date': str(date)[:10], 'value': 0}
        for j in issues:
            for k in j.status_history:
                if k['timestamp'][:10] == str(date)[:10] and k['to'] == 'Done':
                    data_by_date['value'] += 1
        issues_completed_successfully.append(data_by_date)

    return issues_completed_successfully


# Generates gen_issues_moved_back for every date
def gen_issues_moved_back(issues, start_date, end_date, total_days):
    # Set issues that moved back in stages of development.
    issues_moved_back = []
    # Map of issue statuses to their stage as a numerical value
    status_level = {'blocked': 0, 'to do': 1, 'in progress': 2, 'ready for qa': 3, 'in testing': 4, 'rework required': 5, 'po review': 6, 'po approval': 7, 'ready for deployment': 8, "done": 9}
    for i in range(0, total_days):    
        date = start_date + datetime.timedelta(days=i)
        data_by_date = {'date': str(date)[:10], 'misunderstood': 0, 'implementation_failure': 0, 'other': 0, 'total': 0}
        for j in issues:
            for k in j.status_history:
                # Check if the issue moves back
                if k['timestamp'][:10] == str(date)[:10] and status_level[k['to'].lower()] < status_level[k['from'].lower()]:
                    # If it moves from QA, it is an implementation failure
                    if k['from'].lower() == 'ready for qa':
                        data_by_date['implementation_failure'] += 1
                    # If it moves from PO Review, it was misunderstood 
                    elif k['from'].lower() == 'po review':
                        data_by_date['misunderstood'] += 1
                    # Else, add it still
                    else:
                        data_by_date['other'] += 1
        data_by_date['total'] = data_by_date['implementation_failure'] + data_by_date['misunderstood'] + data_by_date['other']
        issues_moved_back.append(data_by_date)
    return issues_moved_back


# Generates gen_issues_out_of_backlog for every date
def gen_issues_out_of_backlog(issues, start_date, end_date, total_days):
    # Set issues that moved from the backlog on this date
    issues_out_of_backlog = []
    for i in range(0, total_days):
        date = start_date + datetime.timedelta(days=i)
        data_by_date = {'date': str(date)[:10], "tasks": 0, "bugs": 0, "story": 0, "other": 0, "total": 0}
        for j in issues:
            for k in j.sprint_backlog_history:
                if k['timestamp'][:10] == str(date)[:10] and k['from'] == 'Backlog':
                    if j.issue_type == 'Task':
                        data_by_date['tasks'] += 1
                    elif j.issue_type == 'Bug':
                        data_by_date['bugs'] += 1
                    elif j.issue_type == 'Story':
                        data_by_date['story'] += 1
                    else:
                        # If the issue type is not one of the default types, increment other
                        data_by_date['other'] += 1
        data_by_date['total'] = data_by_date['tasks'] + data_by_date['bugs'] + data_by_date['story'] + data_by_date['other']
        issues_out_of_backlog.append(data_by_date)
    return issues_out_of_backlog


# Generates gen_issues_in_backlog for every date
def gen_issues_in_backlog(issues, start_date, end_date, total_days):
    # Set issues that moved to the backlog by date
    issues_in_backlog = []
    for i in range(0, total_days):
        date = start_date + datetime.timedelta(days=i)
        data_by_date = {'date': str(date)[:10], "tasks": 0, "bugs": 0, "story": 0, "other": 0, "total": 0}
        for j in issues:
            # Checks if an issues is created in the backlog with no backlog history
            if (j.sprint_backlog_history == False and j.in_backlog == True and str(j.date_created)[:10] == str(date)[:10]):
                if j.issue_type == 'Task':
                    data_by_date['tasks'] += 1
                elif j.issue_type == 'Bug':
                    data_by_date['bugs'] += 1
                elif j.issue_type == 'Story':
                    data_by_date['story'] += 1
                else:
                    # If the issue type is not one of the default types, increment other
                    data_by_date['other'] += 1
            for k in j.sprint_backlog_history:
                if k['timestamp'][:10] == str(date)[:10] and k['to'] == 'Backlog':
                    if j.issue_type == 'Task':
                        data_by_date['tasks'] += 1
                    elif j.issue_type == 'Bug':
                        data_by_date['bugs'] += 1
                    elif j.issue_type == 'Story':
                        data_by_date['story'] += 1
                    else:
                        # If the issue type is not one of the default types, increment other
                        data_by_date['other'] += 1
        data_by_date['total'] = data_by_date['tasks'] + data_by_date['bugs'] + data_by_date['story'] + data_by_date['other']
        issues_in_backlog.append(data_by_date)
    return issues_in_backlog

# Generates issues that are in the backlog on a certain date
def gen_overall_backlog_issues(issues, start_date, end_date, total_days):
    # Sets issues that are currently in the backlog by date
    overall_backlog_issues = []
    for i in range(0, total_days):
        date = start_date + datetime.timedelta(days=i)
        data_by_date = {'date': str(date)[:10], "tasks": 0, "bugs": 0, "story": 0, "other": 0, "total": 0}
        for j in issues:
            # Checks if an issues is in the backlog with no backlog history
            if (len(j.sprint_backlog_history) == 0 and j.in_backlog == True and str(j.date_created)[:10] <= str(date)[:10]):
                if j.issue_type == 'Task':
                    data_by_date['tasks'] += 1
                elif j.issue_type == 'Bug':
                    data_by_date['bugs'] += 1
                elif j.issue_type == 'Story':
                    data_by_date['story'] += 1
                else:
                    # If the issue type is not one of the default types, increment other
                    data_by_date['other'] += 1
            # Checks if the issue is currently in the backlog at the date 
            in_backlog = False
            for k in j.sprint_backlog_history:
                # If issue moved to the backlog before the date, is in backlog until the date of the next entry in the sprint backlog history
                if k['timestamp'][:10] <= str(date)[:10]:
                    if k['to'] == "Backlog":
                        in_backlog = True
                    else:
                        in_backlog = False 
            
            # If we think the issue is not in the backlog, we need to check to see if it was created in the backlog by checking if it moved out of the backlog
            if in_backlog == False:
                # If the issue's first entry in the backlog history was it moving from the backlog, it means it was created in the backlog and should be counted
                # This wasn't checked in the previous loop as we only looked at entries in the backlog history that were before or on the date
                
                if len(j.sprint_backlog_history) != 0 and j.sprint_backlog_history[0]['from'] == "Backlog" and j.sprint_backlog_history[0]['timestamp'][:10] > str(date)[:10] and str(j.date_created)[:10] <= str(date)[:10]:
                    in_backlog = True

            # If the issue is in the backlog, increment the counter based on the issue type
            if in_backlog == True:
                if j.issue_type == 'Task':
                    data_by_date['tasks'] += 1
                elif j.issue_type == 'Bug':
                    data_by_date['bugs'] += 1
                elif j.issue_type == 'Story':
                    data_by_date['story'] += 1
                else:
                    # If the issue type is not one of the default types, increment other
                    data_by_date['other'] += 1
                   
        data_by_date['total'] = data_by_date['tasks'] + data_by_date['bugs'] + data_by_date['story'] + data_by_date['other']
        overall_backlog_issues.append(data_by_date)
    return overall_backlog_issues


# Generates fullview stats for a project
    # Sets average_days_task_overdue
    # Sets total_issues
    # Sets issues_completed_successfully
    # Sets issues_moved_back
    # Sets issues_out_of_backlog
def gen_fullview_stats(project, start_date, end_date, response_json):
    fullview_stats = {}

    # Set average days a task is overdue
    average_days_task_overdue = 0
    overdue_list = []
    for i in project.issues:
        if i.current_status != 'Done' and i.sprint_end_date is not None and i.sprint_end_date < str(end_date)[:10]:
            date_time_sprint_end_date = parser.parse(i.sprint_end_date)
            overdue_list.append((end_date.replace(tzinfo=None) - date_time_sprint_end_date.replace(tzinfo=None)).days)
    if len(overdue_list) > 0:
        average_days_task_overdue = mean(overdue_list)
    fullview_stats['average_days_task_overdue'] = average_days_task_overdue

    # Set total number of issues in the project
    total_issues = len(project.issues)
    fullview_stats['total_issues'] = total_issues

    # Set number of issues completed successfully
    issues_completed_successfully = 0
    # Check if Issue is completed by the end date
    for i in project.issues:
        for j in i.status_history:
            if j['to'] == 'Done' and j['timestamp'][:10] >= str(start_date)[:10] and j['timestamp'][:10] <= str(end_date)[:10]:
                issues_completed_successfully += 1
    fullview_stats['issues_completed_successfully'] = issues_completed_successfully

    # Set issues that moved from the backlog during this time range
    issues_out_of_backlog = {"tasks": 0, "bugs": 0, "story": 0, "other": 0}
    for i in project.issues:
        for j in i.sprint_backlog_history:
            if j['from'] == 'Backlog' and j['timestamp'][:10] >= str(start_date)[:10] and j['timestamp'][:10] <= str(end_date)[:10]:
                if i.issue_type == 'Task':
                    issues_out_of_backlog['tasks'] += 1
                elif i.issue_type == 'Bug':
                    issues_out_of_backlog['bugs'] += 1
                elif i.issue_type == 'Story':
                    issues_out_of_backlog['story'] += 1
                else:
                    issues_out_of_backlog['other'] += 1
    fullview_stats['issues_out_of_backlog'] = issues_out_of_backlog

    # Set issues that moved into the backlog during this time range
    issues_in_backlog = {"tasks": 0, "bugs": 0, "story": 0, "other": 0}
    for i in project.issues:
        # Checks if an issues is created in the backlog with no backlog history
        if i.sprint_backlog_history == False and i.in_backlog == True and str(i.date_created)[:10] >= str(start_date)[:10] and str(i.date_created)[:10] <= str(end_date)[:10]:
                if i.issue_type == 'Task':
                    issues_in_backlog['tasks'] += 1
                elif i.issue_type == 'Bug':
                    issues_in_backlog['bugs'] += 1
                elif i.issue_type == 'Story':
                    issues_in_backlog['story'] += 1
                else:
                    # If the issue type is not one of the default types, increment other
                    issues_in_backlog['other'] += 1
        for j in i.sprint_backlog_history:
            if j['to'] == 'Backlog' and j['timestamp'][:10] >= str(start_date)[:10] and j['timestamp'][:10] <= str(end_date)[:10]:
                if i.issue_type == 'Task':
                    issues_in_backlog['tasks'] += 1
                elif i.issue_type == 'Bug':
                    issues_in_backlog['bugs'] += 1
                elif i.issue_type == 'Story':
                    issues_in_backlog['story'] += 1
                else:
                    issues_out_of_backlog['other'] += 1
    fullview_stats['issues_in_backlog'] = issues_in_backlog

    issues_moved_back = {"misunderstood": 0, "implementation_failure": 0, 'other': 0}
    for i in response_json['issues_moved_back']:
        issues_moved_back['misunderstood'] += i['misunderstood']
        issues_moved_back['implementation_failure'] += i['implementation_failure']
        issues_moved_back['other'] += i['other']
    fullview_stats['issues_moved_back'] = issues_moved_back

    # Generates issues that are in the backlog by the end date
    overall_backlog_issues = {"tasks": 0, "bugs": 0, "story": 0, "other": 0}
    for i in project.issues:
       # Checks if an issues is in the backlog with no backlog history
        if (len(i.sprint_backlog_history) == 0 and i.in_backlog == True and str(i.date_created)[:10] <= str(end_date)[:10]):
            if i.issue_type == 'Task':
                overall_backlog_issues['tasks'] += 1
            elif i.issue_type == 'Bug':
                overall_backlog_issues['bugs'] += 1
            elif i.issue_type == 'Story':
                overall_backlog_issues['story'] += 1
            else:
                # If the issue type is not one of the default types, increment other
                overall_backlog_issues['other'] += 1 
        # Checks if the issue is currently in the backlog by the end date
        in_backlog = False
        for j in i.sprint_backlog_history:
            # If issue moved to the backlog before the end date, is in backlog until the date of the next entry in the sprint backlog history
            if j['timestamp'][:10] <= str(end_date)[:10]:
                if j['to'] == 'Backlog':
                    in_backlog = True
                else:
                    in_backlog = False
            
            # If we think the issue is not in the backlog, we need to check to see if it was created in the backlog by checking if it moved out of the backlog
            if in_backlog == False:
                # If the issue's first entry in the backlog history was it moving from the backlog, it means it was created in the backlog and should be counted
                # This wasn't checked in the previous loop as we only looked at entries in the backlog history that were before or on the end date
                if len(i.sprint_backlog_history) != 0 and i.sprint_backlog_history[0]['from'] == "Backlog" and i.sprint_backlog_history[0]['timestamp'][:10] > str(end_date)[:10] and str(i.date_created)[:10] <= str(end_date)[:10]:
                    in_backlog = True
            
            # If the issue is in the backlog, increment the counter based on the issue type
            if in_backlog == True:
                if i.issue_type == 'Task':
                    overall_backlog_issues['tasks'] += 1
                elif i.issue_type == 'Bug':
                    overall_backlog_issues['bugs'] += 1
                elif i.issue_type == 'Story':
                    overall_backlog_issues['story'] += 1
                else:
                    # If the issue type is not one of the default types, increment other
                    overall_backlog_issues['other'] += 1 
    fullview_stats['overall_backlog_issues'] = overall_backlog_issues

    return fullview_stats