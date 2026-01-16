import traceback
import sys
sys.path.append("..")

from event_backend.jira_handler import *
from event_backend.confluence_handler import *

from fastapi import Request, FastAPI, Body, HTTPException
from fastapi_utils.tasks import repeat_every
import uvicorn

from dotenv import load_dotenv
load_dotenv()
SSL_KEYFILE = os.environ.get("SSL_KEYFILE")
SSL_CERTFILE = os.environ.get("SSL_CERTFILE")
SSL_CA_CERTS = os.environ.get("SSL_CA_CERTS")

app = FastAPI()

class bcolors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'

    def disable(self):
        self.HEADER = ''
        self.OKBLUE = ''
        self.OKGREEN = ''
        self.WARNING = ''
        self.FAIL = ''
        self.ENDC = ''



##########################################################
##                 Jira Issue Endpoints                 ##
##########################################################

@app.post("/jirawebhook/issuecreated/{project_id}", status_code=201)
async def add_issue(request: Request, project_id: str):
    print(await request.json())
    response = handle_issue_created_event(await request.json(), project_id)

    # succesfully created issue
    if "Failed" not in response:
        return {"issue_id": response["issue_id"], "project_id": response["project_id"]}

    # failed to put issue into DB
    else:
        raise HTTPException(status_code=500, detail="Failed to Put Issue into DB during create")

@app.post('/jirawebhook/issueupdated/{project_id}', status_code=201)
async def update_issue(request: Request, project_id: str):
    print(await request.json())
    response = handle_issue_updated_event(await request.json(), project_id)

    # succesfully updated issue
    if "Failed" not in response:
        return {"issue_id": response["issue_id"], "project_id": response["project_id"]}

    # failed to get issue to update from DB
    elif response["Failed"] == "Get":
        raise HTTPException(status_code=500, detail="Failed to Get Issue from DB during update")

    # failed to put updated issue back into DB
    else:
        raise HTTPException(status_code=500, detail="Failed to Put Issue into DB during update")


@app.post('/jirawebhook/issuedeleted/{project_id}', status_code=201)
async def delete_issue(request: Request, project_id: str):
    print(await request.json())
    response = handle_issue_deleted_event(await request.json(), project_id)

    # succesfully deleted issue
    if "Failed" not in response:
        return {"issue_id": response["issue_id"], "project_id": response["project_id"]}

    # failed to delete issue from DB
    else:
        raise HTTPException(status_code=500, detail="Failed to Delete Issue from DB during delete")

##########################################################
##                Jira Project Endpoints                ##
##########################################################

@app.post('/jirawebhook/projectcreated/{project_id}', status_code=201)
async def add_project(request: Request, project_id: str):
    print(await request.json())
    response = handle_project_created_event(await request.json(), project_id)

    # succesfully created project
    if "Failed" not in response:
        return {"project_id": response["project_id"]}

    # failed to put project into DB
    else:
        raise HTTPException(status_code=500, detail="Failed to Put Project into DB during create")

@app.post('/jirawebhook/projectupdated/{project_id}', status_code=201)
async def update_project(request: Request, project_id: str):
    print(await request.json())
    response = handle_project_updated_event(await request.json(), project_id)

    # succesfully updated project
    if "Failed" not in response:
        return {"project_id": response["project_id"]}

    # failed to get project to update from DB
    elif response["Failed"] == "Get":
        raise HTTPException(status_code=500, detail="Failed to Get Project into DB during update")

    # failed to put project into DB
    else:
        raise HTTPException(status_code=500, detail="Failed to Put Project into DB during update")
    
@app.post('/jirawebhook/projectdeleted/', status_code=201)
async def delete_project(request: Request):
    print(await request.json())
    response = handle_project_deleted_event(await request.json())

    # succesfully deleted project
    if "Failed" not in response:
        return {"project_id": response["project_id"]} 

    # failed to delete project from DB
    else:
        raise HTTPException(status_code=500, detail="Failed to Delete Project from DB during delete")



##########################################################
##                Confluence Data Fetch                 ##
##########################################################

@app.on_event("startup")
@repeat_every(seconds=60 * 5)  # 5 minute interval
async def get_confluence():
    try:
        response = pull_confluence_data()
        print(bcolors.OKGREEN + "INFO" + bcolors.ENDC + ":     Pulled Confluence data. {} pages Created, {} pages Updated, {} pages Deleted".format(response["created"], response["updated"], response["deleted"]))
        return response
    except:
        print(bcolors.FAIL + "INFO" + bcolors.ENDC + ":     Failed attempt to pull Confluence data.")
        return {"Error": "Failed attempt to pull Confluence data."}



##########################################################
##                Uvicorn Server Startup                ##
##########################################################

if __name__ == '__main__': 
    uvicorn.run("event_main:app", port=443, host='0.0.0.0', reload=True, ssl_keyfile=SSL_KEYFILE, ssl_certfile=SSL_CERTFILE, ssl_ca_certs=SSL_CA_CERTS)

