from configparser import ConfigParser

class Config:
    def __init__(self, config_file = "./src/langgraph/ui/ui_config_file.ini"):
        self.config = ConfigParser()
        self.config.read(config_file)

    def get_page_title(self):
        return self.config["DEFAULT"].get("PAGE_TITLE")
    
    def get_log_input(self):
        return self.config["DEFAULT"].get("LOG_INPUT").split(", ")