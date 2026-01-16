import sys
sys.path.append("..")

import json
import zipfile
import os
import csv

from database.db_util import *

##########################################################
##              Zip File Creation from CSV              ##
##########################################################
def zip_csv_files(csv_file_path, zip_file_path, file_identifier):

    # get all files in the csv directory
    files = os.listdir(csv_file_path)

    files_py = []

    # for each file check if csv and if it matches the file_identifier
    # if so then append to files to be zipped
    for f in files:
        if f.endswith('csv') and f.startswith(file_identifier):
            fff = os.path.join(csv_file_path, f)
            files_py.append(fff)

    ZipFile = zipfile.ZipFile(zip_file_path + file_identifier + ".zip", "w" )
    
    for a in files_py:
        ZipFile.write(a, compress_type=zipfile.ZIP_DEFLATED)
    ZipFile.close()



##########################################################
##              Generate CSV Files for Jira             ##
##########################################################
def generate_jira_csv(json_file_path, csv_file_path, file_identifier):
    # fetch json file
    jira_json = json.load(open(json_file_path + file_identifier + "_jira.json"))

    # issues_completed_successfully file
    with open(csv_file_path + file_identifier + "_issues_completed.csv", 'w', encoding='UTF8', newline='') as f:
        writer = csv.writer(f)

        # write header
        header = ['Date', 'Value']
        writer.writerow(header)

        data = []
        for dictionary in jira_json["issues_completed_successfully"]:
            data.append(dictionary.values())

        # write data
        writer.writerows(data)


    # issues_moved_back
    with open(csv_file_path + file_identifier + "_issues_moved_back.csv", 'w', encoding='UTF8', newline='') as f:
        writer = csv.writer(f)

        # write header
        header = ['Date', 'Misunderstood', 'Implementation Failure', 'Other', 'Total']
        writer.writerow(header)

        data = []
        for dictionary in jira_json["issues_moved_back"]:
            data.append(dictionary.values())

        # write data
        writer.writerows(data)

    # issues_out_of_backlog
    with open(csv_file_path + file_identifier + "_issues_out_of_backlog.csv", 'w', encoding='UTF8', newline='') as f:
        writer = csv.writer(f)

        # write header
        header = ['Date', 'Bugs', 'Tasks', 'Story', 'Other', 'Total']
        writer.writerow(header)

        data = []
        for dictionary in jira_json["issues_out_of_backlog"]:
            data.append(dictionary.values())

        # write data
        writer.writerows(data)

    # issues_in_backlog
    with open(csv_file_path + file_identifier + "_issues_in_backlog.csv", 'w', encoding='UTF8', newline='') as f:
        writer = csv.writer(f)

        # write header
        header = ['Date', 'Bugs', 'Tasks', 'Story', 'Other', 'Total']
        writer.writerow(header)

        data = []
        for dictionary in jira_json["issues_in_backlog"]:
            data.append(dictionary.values())

        # write data
        writer.writerows(data)
    

    # overall_backlog_issues
    with open(csv_file_path + file_identifier + "_overall_backlog_issues.csv", 'w', encoding='UTF8', newline='') as f:
        writer = csv.writer(f)

        # write header
        header = ['Date', 'Bugs', 'Tasks', 'Story', 'Other', 'Total']
        writer.writerow(header)

        data = []
        for dictionary in jira_json["overall_backlog_issues"]:
            data.append(dictionary.values())

        # write data
        writer.writerows(data)

    # fullview
    with open(csv_file_path + file_identifier + "_Fullview.csv", 'w', encoding='UTF8', newline='') as f:
        writer = csv.writer(f)

        # write header
        header = ['Metric', 'Total']
        writer.writerow(header)

        data = []
        for stat, value in jira_json["fullview"].items():
            # normal case where its just an int value
            if type(value) is int:
                data.append([stat, value])

            # case where a dictionary is the value
            if type(value) is dict:
                for k, v in value.items():
                    new_name = stat.replace("issues", k)
                    data.append([new_name, v])

        # write data
        writer.writerows(data)



##########################################################
##           Generate CSV Files for Confluence          ##
##########################################################
def generate_confluence_csv(json_file_path, csv_file_path, file_identifier):
    # fetch json file
    confluence_json = json.load(open(json_file_path + file_identifier + "_confluence.json"))

    # pages_created
    with open(csv_file_path + file_identifier + "_pages_created.csv", 'w', encoding='UTF8', newline='') as f:
        writer = csv.writer(f)

        # write header
        header = ['Date', 'Value']
        writer.writerow(header)

        data = []
        for dictionary in confluence_json["pages_created"]:
            data.append(dictionary.values())

        # write data
        writer.writerows(data)

    # pages_updated
    with open(csv_file_path + file_identifier + "_pages_updated.csv", 'w', encoding='UTF8', newline='') as f:
        writer = csv.writer(f)

        # write header
        header = ['Date', 'Value']
        writer.writerow(header)

        data = []
        for dictionary in confluence_json["pages_updated"]:
            data.append(dictionary.values())

        # write data
        writer.writerows(data)
    
    # fullview