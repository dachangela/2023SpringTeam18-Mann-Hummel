# Jira project class
class Project:
    # Initializes object
    def __init__(self, json):
        temp_project = json
        
        self.project_id = temp_project['Item']['project_ID']
        self.project_name = temp_project['Item']['JSON_data']['project_name']
        self.project_key = temp_project['Item']['JSON_data']['project_key']
        self.date_created = temp_project['Item']['JSON_data']['date_created']
        self.issues = None
        self.json = json

    # Sets list of issues related to the project
    def set_issues(self, issues):
        self.issues = issues

    # Specifies print() behavior
    def __str__(self):
        response = f"JSON: {self.json} Issues: {self.issues}"