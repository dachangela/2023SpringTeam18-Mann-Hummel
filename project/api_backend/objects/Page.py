# Confluence page class
class Page:
    # Initalizes object
    def __init__(self, json):
        temp_page = json

        self.page_id = temp_page['page_ID']
        self.project_id = temp_page['project_ID']
        self.title = temp_page['JSON_data']['title']
        self.date_created = temp_page['JSON_data']['date_created']
        if temp_page['JSON_data']['updates_after_creation'] == 0:
            self.last_update = None
        else:
            self.last_update = temp_page['JSON_data']['last_update']
        self.updates_after_creation = temp_page['JSON_data']['updates_after_creation']
        self.update_history = temp_page['JSON_data']['update_history']
        self.json = json

    # Specifies print() behavior
    def __str__(self):
        return str(self.json)