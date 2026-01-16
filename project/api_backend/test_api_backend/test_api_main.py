import sys
sys.path.append("..")

from fastapi.testclient import TestClient
import api_backend
import json
import os
import requests
import shutil
import pytest

from ..api_main import app
from ..api_main import csv_file_path, zip_file_path, json_file_path

client = TestClient(app)

def setup():
    if not os.path.exists(csv_file_path):
        os.makedirs(csv_file_path)
    if not os.path.exists(json_file_path):
        os.makedirs(json_file_path)
    if not os.path.exists(zip_file_path):
        os.makedirs(zip_file_path)

def tear_down():
    shutil.rmtree("./tmp", ignore_errors=True)

def test_get_projects():
    response = client.get("/api/projects/")
    assert response.status_code == 200 
    assert "Projects" in response.json()

def test_get_jira_statistics():
    setup()

    start_date = "2022-03-30T09:26:27.033000"
    end_date = "2023-04-13T09:26:44.168000"
    project_id = 10038
    response = client.get("/api/jira/statistics/" + str(project_id) + "?start_date=" + start_date + "&end_date=" + end_date)
    assert response.status_code == 500

    start_date = "2023-03-30T09:26:27.033000"
    end_date = "2023-04-13T09:26:44.168000"
    project_id = 10038
    response = client.get("/api/jira/statistics/" + str(project_id) + "?start_date=" + start_date + "&end_date=" + end_date)
    assert response.status_code == 200

    tear_down()

def test_get_confluence_statistics():
    setup()

    start_date = "2022-03-30T09:26:27.033000"
    end_date = "2023-04-13T09:26:44.168000"
    project_id = 10038
    response = client.get("/api/confluence/statistics/" + str(project_id) + "?start_date=" + start_date + "&end_date=" + end_date)
    assert response.status_code == 500

    start_date = "2023-03-30T09:26:27.033000"
    end_date = "2023-04-13T09:26:44.168000"
    project_id = 10038
    response = client.get("/api/confluence/statistics/" + str(project_id) + "?start_date=" + start_date + "&end_date=" + end_date)
    assert response.status_code == 200

    tear_down()