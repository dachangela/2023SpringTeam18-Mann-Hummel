import json
import os
from dateutil import parser
import sys
sys.path.append("..")
from database.db_util import *
from api_backend.confluence_stat_generation import *
from api_backend.objects.Page import *

class TestClass:

    def test_generate_confluence_stats(self):

        # Creates 5 pages for a project and puts them in the database
        pid = "99999"
        json_data = json.dumps({'project_id': '99999', 'project_name': 'Test Project 1', 'project_key': 'TP1', 'date_created': '2023-03-02T11:02:54.656000'})
        put_jira_project(str(pid), json_data)

        pa_id_0 = "99999"
        page_0_json = json.dumps(json.load(open('./test_api_backend/page_json/page_0.json')))
        put_confluence_page(pid, pa_id_0, page_0_json)
        
        pa_id_1 = "99998"
        page_1_json = json.dumps(json.load(open('./test_api_backend/page_json/page_1.json')))
        put_confluence_page(pid, pa_id_1, page_1_json)

        pa_id_2 = "99997"
        page_2_json = json.dumps(json.load(open('./test_api_backend/page_json/page_2.json')))
        put_confluence_page(pid, pa_id_2, page_2_json)

        pa_id_3 = "99996"
        page_3_json = json.dumps(json.load(open('./test_api_backend/page_json/page_3.json')))
        put_confluence_page(pid, pa_id_3, page_3_json)

        pa_id_4 = "99995"
        page_4_json = json.dumps(json.load(open('./test_api_backend/page_json/page_4.json')))
        put_confluence_page(pid, pa_id_4, page_4_json)

        # Retrieving the pages and ensuring that they're the ones we expect
        retrieved_pages = get_confluence_pages_by_project(pid)
        assert retrieved_pages[0]["JSON_data"]["page_id"] == pa_id_4
        assert retrieved_pages[1]["JSON_data"]["page_id"] == pa_id_3
        assert retrieved_pages[2]["JSON_data"]["page_id"] == pa_id_2
        assert retrieved_pages[3]["JSON_data"]["page_id"] == pa_id_1
        assert retrieved_pages[4]["JSON_data"]["page_id"] == pa_id_0

        # Creating a start and end date to be used to generate statistics
        start_date = '2023-04-01T13:38:26.602Z'
        end_date = '2023-04-7T13:38:26.602Z'

        # Generate statistics based on the start and end date
        statistics = generate_confluence_stats(pid, start_date, end_date)
        statistics = json.loads(statistics)

        # Deleting the items we put into the database so as to not create misleading data.
        delete_confluence_page(str(pid), pa_id_0)
        delete_confluence_page(str(pid), pa_id_1)
        delete_confluence_page(str(pid), pa_id_2)
        delete_confluence_page(str(pid), pa_id_3)
        delete_confluence_page(str(pid), pa_id_4)
        delete_jira_project(str(pid))
        
        # Asserts the total number of issues created and updated are correct
        assert statistics['total_content_generated']['total_pages_created'] == 4
        assert statistics['total_content_generated']['total_pages_updated'] == 16

        # Asserts the statistics for day 1 (2023-04-01) are correct
        assert statistics['pages_created'][0]['date'] == '2023-04-01'
        assert statistics['pages_created'][0]['value'] == 2
        assert statistics['pages_updated'][0]['date'] == '2023-04-01'
        assert statistics['pages_updated'][0]['value'] == 2

        # Asserts the statistics for day 2 (2023-04-02) are correct
        assert statistics['pages_created'][1]['date'] == '2023-04-02'
        assert statistics['pages_created'][1]['value'] == 0
        assert statistics['pages_updated'][1]['date'] == '2023-04-02'
        assert statistics['pages_updated'][1]['value'] == 1

        # Asserts the statistics for day 3 (2023-04-03) are correct
        assert statistics['pages_created'][2]['date'] == '2023-04-03'
        assert statistics['pages_created'][2]['value'] == 0
        assert statistics['pages_updated'][2]['date'] == '2023-04-03'
        assert statistics['pages_updated'][2]['value'] == 3
        
        # Asserts the statistics for day 4 (2023-04-04) are correct
        assert statistics['pages_created'][3]['date'] == '2023-04-04'
        assert statistics['pages_created'][3]['value'] == 1
        assert statistics['pages_updated'][3]['date'] == '2023-04-04'
        assert statistics['pages_updated'][3]['value'] == 1

        # Asserts the statistics for day 5 (2023-04-05) are correct
        assert statistics['pages_created'][4]['date'] == '2023-04-05'
        assert statistics['pages_created'][4]['value'] == 0
        assert statistics['pages_updated'][4]['date'] == '2023-04-05'
        assert statistics['pages_updated'][4]['value'] == 8

        # Asserts the statistics for day 6 (2023-04-06) are correct
        assert statistics['pages_created'][5]['date'] == '2023-04-06'
        assert statistics['pages_created'][5]['value'] == 0
        assert statistics['pages_updated'][5]['date'] == '2023-04-06'
        assert statistics['pages_updated'][5]['value'] == 0

        # Asserts the statistics for day 7 (2023-04-07) are correct
        assert statistics['pages_created'][6]['date'] == '2023-04-07'
        assert statistics['pages_created'][6]['value'] == 1
        assert statistics['pages_updated'][6]['date'] == '2023-04-07'
        assert statistics['pages_updated'][6]['value'] == 1