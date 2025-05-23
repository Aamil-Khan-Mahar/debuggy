# Dependencies
import threading
import json
from queue import Queue

# Models
from Code.Models import FinderLLM, DebuggerLLM, TesterLLM
from Code.App import BugReportsThread, CodeMappingManager
from Code.Env import get_logger


# Logger
logger = get_logger(__name__)

# LLM Thread class
class LLMThread(threading.Thread):
    """
    This class wraps the LLMs and runs them in a separate thread to avoid any blocking issues.
    """
    def __init__(self, bug_reports_server: BugReportsThread, code_mapping_manager: CodeMappingManager):
        """
        Initialize the LLMThread with the given host and port.
        
        :param bug_reports_server: The BugReportsThread instance to send bug reports to.
        :type bug_reports_server: BugReportsThread
        :param code_mapping_manager: The CodeMappingManager instance to manage code mappings.
        :type code_mapping_manager: CodeMappingManager
        """
        super().__init__()
        self.bug_reports_server = bug_reports_server
        self.code_mapping_manager = code_mapping_manager
        self.finder_llm = FinderLLM()
        self.debugger_llm = DebuggerLLM()
        self.tester_llm = TesterLLM()
        self.resolved_reports = {}
        
    def get_unresolved_reports(self):
        """
        Get the unresolved reports from the bug reports server.
        
        :return: A list of unresolved bug reports.
        :rtype: list
        """
        try:    
            unresolved_reports = []
            email_reports = self.bug_reports_server.email_reports
            slack_reports = self.bug_reports_server.slack_reports
            while not email_reports.empty():
                report = email_reports.get()
                unresolved_reports.append(report)
            while not slack_reports.empty():
                report = slack_reports.get()
                unresolved_reports.append(report)
            return unresolved_reports
        except Exception as e:
            logger.error(f"Error getting unresolved reports: {e}")
            
    def run(self):
        """
        Run the LLM thread.
        
        This method runs in a separate thread and processes the bug reports.
        It uses the FinderLLM to find the relevant code, the DebuggerLLM to debug the code,
        and the TesterLLM to test the code.
        """
        while True:
            unresolved_reports = self.get_unresolved_reports()
            for report in unresolved_reports:
                report_id = report['reportID']
                bug_report = report['text']
                code_mapping = self.code_mapping_manager