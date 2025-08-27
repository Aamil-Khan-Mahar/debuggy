from .EmailThread import EmailServer
from .SlackThread import SlackServer
from .LLMThread import LLMThread
from .BugReportsThread import BugReportsThread
from .CodeMappingManager import CodeMappingManager

# Dependencies
import os
import pathlib
from Code.Env import get_logger

# Logger
logger = get_logger(__name__)

class App:
    def __init__(self):
        self.email_server = EmailServer()
        self.slack_server = SlackServer()
        self.bug_reports_server = BugReportsThread(4091, 4090)
        self.code_mapping_manager = CodeMappingManager(os.path.join(pathlib.Path(__file__).parent.parent, 'Data', 'Codebase'), os.path.join(pathlib.Path(__file__).parent.parent, 'Data', 'Mappings'), os.path.join(pathlib.Path(__file__).parent.parent, 'Data', 'New_Mappings'))
        self.llm_thread = LLMThread(self.bug_reports_server, self.code_mapping_manager)
        logger.info("App initialized.")

    def start(self):
        logger.info("Starting Email Server...")
        self.email_server.start()
        logger.info("Starting Slack Server...")
        self.slack_server.start()
        logger.info("Starting Bug Reports Thread...")
        self.bug_reports_server.start()
        logger.info("Starting LLM Thread...")
        self.llm_thread.start()
        logger.info("All services started.")

    def join(self):
        self.email_server.join()
        self.slack_server.join()
        self.bug_reports_server.join()
        self.llm_thread.join()
        logger.info("All services stopped.")

start = App()
start.start()