# Jira issue class
class Issue:
    # Initializes object
    def __init__(self, json):
        temp_issue = json

        self.issue_id = temp_issue['issue_ID']
        self.project_id = temp_issue['project_ID']
        self.project_key = temp_issue['JSON_data']['project_key']
        self.date_created = date_created = temp_issue['JSON_data']['date_created']
        self.in_backlog = temp_issue['JSON_data']['in_backlog']

        if (not self.in_backlog):
            self.sprint_start_date = temp_issue['JSON_data']['sprint_start_date']
            self.sprint_end_date = temp_issue['JSON_data']['sprint_end_date']
            self.current_sprint = temp_issue['JSON_data']['current_sprint']
        else:
            self.sprint_start_date = None
            self.sprint_end_date = None
            self.current_sprint = None

        self.issue_type = temp_issue['JSON_data']['issue_type']
        self.sprint_backlog_history = temp_issue['JSON_data']['sprint_backlog_history']
        self.current_status = temp_issue['JSON_data']['current_status']
        self.status_history = temp_issue['JSON_data']['status_history']
        self.json = json

    # Specifies print() behavior
    def __str__(self):
        return str(self.json)