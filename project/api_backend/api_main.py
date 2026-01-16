import sys
sys.path.append("..")

from fastapi import Request, FastAPI, Body, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

import uvicorn
import json
import os
import shutil

from database.db_util import *
from api_backend.jira_stat_generation import *
from api_backend.confluence_stat_generation import *
from api_backend.generate_csv import *

# csv file path
csv_file_path = "./tmp/csv_files/"

# json file path
json_file_path = "./tmp/json_files/"

# json file path
zip_file_path = "./tmp/zip_files/"

app = FastAPI()

#CORS related setup
origins = [
    "http://localhost:3000",
    "http://localhost:3001",
    "http://localhost:3002",
    "http://localhost:3003",
    "http://localhost:3004"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#########################################################
#                  Start Up Procedure                  ##
#########################################################
@app.on_event("startup")
async def setup_paths():
    if not os.path.exists(csv_file_path):
        os.makedirs(csv_file_path)
    if not os.path.exists(json_file_path):
        os.makedirs(json_file_path)
    if not os.path.exists(zip_file_path):
        os.makedirs(zip_file_path)


#########################################################
#                  Shutdown Procedure                  ##
#########################################################
@app.on_event("shutdown")
async def setup_paths():
    shutil.rmtree("./tmp", ignore_errors=True)


#########################################################
#                  Start Up Procedure                  ##
#########################################################
@app.on_event("startup")
async def setup_paths():
    if not os.path.exists(csv_file_path):
        os.makedirs(csv_file_path)
    if not os.path.exists(json_file_path):
        os.makedirs(json_file_path)
    if not os.path.exists(zip_file_path):
        os.makedirs(zip_file_path)



#########################################################
#                  Shutdown Procedure                  ##
#########################################################
@app.on_event("shutdown")
async def teardown_paths():
    shutil.rmtree("./tmp", ignore_errors=True)



##########################################################
##                   Project Endpoint                   ##
##########################################################

@app.get("/api/projects/", status_code=200)
async def get_projects():
    projects = get_all_jira_projects()
    return {"Projects": projects}



##########################################################
##               Jira Statistics Endpoint               ##
##########################################################

@app.get("/api/jira/statistics/{project_id}", status_code=200)
async def get_jira_statistics(project_id: str, start_date: str, end_date: str):
    file_identifier = project_id + "_" + start_date[:10] + "_" + end_date[:10]

    # Attempt to get data
    try:
        response = generate_jira_stats(project_id, start_date, end_date)

        # Writing to jira json file
        with open(json_file_path + file_identifier + "_jira.json", "w") as outfile:
            outfile.write(response)
        
    except ValueError as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    return json.loads(response)

##########################################################
##            Confluence Statistics Endpoint            ##
##########################################################

@app.get('/api/confluence/statistics/{project_id}', status_code=200)
async def get_confluence_statistics(project_id: str, start_date: str, end_date: str):
    file_identifier = project_id + "_" + start_date[:10] + "_" + end_date[:10]

    # Function call to get Statistics goes here for now we return a sample JSON
    # dates should be ISO 8601 format
    try:
        response = generate_confluence_stats(project_id, start_date, end_date)

        # Writing to jira json file
        with open(json_file_path + file_identifier + "_confluence.json", "w") as outfile:
            outfile.write(response)

    except ValueError as e:
        raise HTTPException(status_code=500, detail=str(e))

    return json.loads(response)
    
##########################################################
##             Download Statistics Endpoint             ##
##########################################################

@app.get("/api/statistics/download/{project_id}", status_code=200, response_class=FileResponse)
async def get_statistics_csv(project_id: str, start_date: str, end_date: str, jira: bool, confluence: bool):
    file_identifier = project_id + "_" + start_date[:10] + "_" + end_date[:10]

    if (jira == True):
        # generate jira csv
        generate_jira_csv(json_file_path, csv_file_path, file_identifier)

    if (confluence == True):
        # generate confluence csv
        generate_confluence_csv(json_file_path, csv_file_path, file_identifier)

    if (jira == False and confluence == False):
        raise HTTPException(status_code=500, detail="You must specify the Atlassian services for which you want raw statistics.")

    zip_csv_files(csv_file_path, zip_file_path, file_identifier)

    return zip_file_path + file_identifier + ".zip"

##########################################################
##             Download Statistics Endpoint             ##
##########################################################

@app.get("/api/statistics/download/{project_id}", status_code=200, response_class=FileResponse)
async def get_statistics_csv(project_id: str, start_date: str, end_date: str, jira: bool, confluence: bool):
    file_identifier = project_id + "_" + start_date[:10] + "_" + end_date[:10]

    if (jira == True):
        # generate jira csv
        generate_jira_csv(json_file_path, csv_file_path, file_identifier)

    if (confluence == True):
        # generate confluence csv
        generate_confluence_csv(json_file_path, csv_file_path, file_identifier)

    if (jira == False and confluence == False):
        raise HTTPException(status_code=400, detail="You must specify the Atlassian services for which you want raw statistics.")

    zip_csv_files(csv_file_path, zip_file_path, file_identifier)

    return zip_file_path + file_identifier + ".zip"



##########################################################
##                Uvicorn Server Startup                ##
##########################################################

if __name__ == '__main__': 
    uvicorn.run("api_main:app", port=8080, host='0.0.0.0', reload=True)
