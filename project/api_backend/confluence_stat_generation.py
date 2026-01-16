import json
from dateutil import parser
import datetime
import sys
sys.path.append("..")
from api_backend.objects.Page import *
from api_backend.objects.Project import *
from database.db_util import *


# Function to generate Confluence statistics
# Takes in a project ID, start date, and end dates as parameters
# Returns JSON of aggregated statistics
def generate_confluence_stats(project_id, start_date, end_date):
    # Create Project object
    project_json = get_jira_project(project_id)
    print(project_json)
    project = Project(project_json)
    
    # Create list of Page objects  
    page_json = get_confluence_pages_by_project(project_id)
    page_list = []
    for i in page_json:
        page_list.append(Page(i))
    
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
    if str(iso_start_date)[:10] < str(project.date_created)[:10]:
        raise ValueError("Statistics cannot be generated before project creation date.")
    # Check if end date is before start date
    if str(iso_end_date)[:10] < str(iso_start_date)[:10]:
        raise ValueError("End date cannot be before start date.")

    #Generate final JSON
    response_json = {}

    # Generates pages created by date
    response_json['pages_created'] = gen_pages_created(page_list, iso_start_date, iso_end_date, total_days)
    
    # Generates pages updated by date
    response_json['pages_updated'] = gen_pages_updated(page_list, iso_start_date, iso_end_date, total_days)
    
    # Generates total content generated, which includes pages created and updated
    response_json['total_content_generated'] = gen_total_content_generated(response_json)

    return json.dumps(response_json)


# Generates pages_created for every date
def gen_pages_created(pages, start_date, end_date, total_days):
    # Set pages that were created on this date
    pages_created = []
    for i in range(0, total_days):
        date = start_date.replace(tzinfo=None) + datetime.timedelta(days = i)
        data_by_date = {'date': str(date)[:10], 'value': 0}
        for j in pages:
            if str(j.date_created)[:10] == str(date)[:10]:
                data_by_date['value'] += 1
        pages_created.append(data_by_date)
    return pages_created


# Generates pages_updated for every date
def gen_pages_updated(pages, start_date, end_date, total_days):
    # Set pages that were updated on this date
    pages_updated = []
    for i in range(0, total_days):
        date = start_date.replace(tzinfo=None) + datetime.timedelta(days = i)
        data_by_date = {'date': str(date)[:10], 'value': 0}
        for j in pages:
            for k in j.update_history:
                if k[:10] == str(date)[:10]:
                    data_by_date['value'] += 1
        pages_updated.append(data_by_date)
    return pages_updated


# Generates total_content_generated, which includes total_pages_created and total_pages_updated
def gen_total_content_generated(response_json):
    # Sets total number of pages updated and created
    total_content_generated = {'total_pages_created': 0, 'total_pages_updated': 0}
    
    # Sets total number of pages created
    for i in response_json['pages_created']:
        total_content_generated['total_pages_created'] += i['value']

    # Sets total number of pages updated
    for j in response_json['pages_updated']:
        total_content_generated['total_pages_updated'] += j['value']

    return total_content_generated
