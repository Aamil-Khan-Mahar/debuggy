# Dependencies
import threading
import json
import os
import pathlib
import time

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

    def __init__(
        self,
        bug_reports_server: BugReportsThread,
        code_mapping_manager: CodeMappingManager,
    ) -> None:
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
        self.code_mapping_manager.load_mappings()
        self.code_mapping_manager.create_unmapped_mappings()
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

    def find(
        self, report_id: str, bug_report: str, code_mappings: dict[str, str]
    ) -> str:
        """
        Find the code file for the given bug report.

        :param report_id: The ID of the bug report.
        :type report_id: str
        :param bug_report: The text of the bug report.
        :type bug_report: str
        :param code_mappings: The current code mappings.
        :type code_mappings: dict
        :return: The filename of the code file.
        :rtype: str
        """
        logger.info(f"Finding code file for bug report {report_id}")
        code_filename = self.finder_llm.find(bug_report, code_mappings)
        if code_filename["Filename"] not in os.listdir(
            self.code_mapping_manager.codebase_path
        ):
            logger.error(
                f"Code file {code_filename['Filename']} not found in codebase."
            )
            return None
        logger.info(
            f"Found code file {code_filename['Filename']} for bug report {report_id}"
        )
        code_file = None
        try:
            code_file = os.path.join(
                self.code_mapping_manager.codebase_path, code_filename["Filename"]
            )
            with open(code_file, "r") as file:
                code_content = file.read()
            return code_content
        except Exception as e:
            logger.error(f"Error reading code file {code_filename['Filename']}: {e}")
            return None

    def debug(self, report_id: str, code_file: str, bug_report: str):
        """
        Debug the code file for the given bug report.

        :param report_id: The ID of the bug report.
        :type report_id: str
        :param code_file: The content of the code file to debug.
        :type code_file: str
        :param bug_report: The text of the bug report.
        :type bug_report: str
        :return: The debugged code file content.
        :rtype: str
        """
        logger.info(f"Debugging code file for bug report {report_id}")
        debugged_code = self.debugger_llm.debug(bug_report, code_file)
        if debugged_code is None:
            logger.error(f"Could not debug code file for bug report {report_id}.")
            return None
        logger.info(f"Debugged code file for bug report {report_id}")
        return debugged_code

    def test(
        self, bug_report: str, code_mappings: dict[str, str], debugged_code: str
    ) -> tuple[dict[str], dict[str]]:
        """
        Test the debugged code for the given bug report.
        :param bug_report: The text of the bug report.
        :type bug_report: str
        :param code_mappings: The current code mappings.
        :type code_mappings: dict
        :param debugged_code: The content of the debugged code file.
        :type debugged_code: str
        :return: A tuple containing the evaluation results and the new code mappings.
        :rtype: tuple[dict, dict]
        """
        logger.info("Testing debugged code for bug report")
        evaluation, new_code_mappings = self.tester_llm.test(
            bug_report, code_mappings, debugged_code
        )
        if evaluation is None:
            logger.error("Could not test debugged code for bug report.")
            return None, None
        logger.info("Tested debugged code for bug report")
        return evaluation, new_code_mappings

    def fetch_resolved_reports(self):
        """
        Load existing resolved reports from the JSON file.
        """
        try:
            with open(
                os.path.join(
                    pathlib.Path(__file__).parent.parent,
                    "Data",
                    "resolved_reports.json",
                ),
                "w",
            ) as json_file:
                self.resolved_reports = json.load(json_file)
            logger.info("Resolved Reports Fetched.")
        except Exception:
            self.resolved_reports = {}
            logger.info("No existing resolved reports found. Starting fresh.")

    def save_resolved_reports(self):
        """
        Save the resolved reports to a JSON file.
        """
        try:
            with open(
                os.path.join(
                    pathlib.Path(__file__).parent.parent,
                    "Data",
                    "resolved_reports.json",
                ),
                "w",
            ) as json_file:
                json.dump(self.resolved_reports, json_file, indent=4)
            logger.info("Resolved Reports Saved.")
        except Exception as e:
            logger.error(f"Error saving resolved reports: {e}")

    def run(self):
        """
        Run the LLM thread.

        This method runs in a separate thread and processes the bug reports.
        It uses the FinderLLM to find the relevant code, the DebuggerLLM to debug the code,
        and the TesterLLM to test the code.
        """
        self.fetch_resolved_reports()
        updated = True
        while True:
            unresolved_reports = self.get_unresolved_reports()
            for report in unresolved_reports:
                start_timestamp = time.time()
                report_id = report["reportID"]
                bug_report = report["text"]
                code_mappings = self.code_mapping_manager.current_code_mappings
                try:
                    # Finder LLM to find the code file for the bug report
                    code_file = self.find(report_id, bug_report, code_mappings)
                    if code_file is None:
                        continue

                    tries = 1
                    resolved = False
                    efforts = {}
                    while not resolved and tries < 3:
                        # Debugger LLM to debug the code file
                        debugged_code = self.debug(report_id, code_file, bug_report)
                        if debugged_code is None:
                            tries += 1
                            continue
                        debugged_code = debugged_code["Corrected_code_file"]
                        efforts[f"Try-{tries}"] = debugged_code
                        # Tester LLM to test the debugged code file
                        evaluation, new_code_mappings = self.test(
                            bug_report, code_mappings, debugged_code
                        )
                        if evaluation is None:
                            tries += 1
                            continue

                        resolved = "true" in evaluation["Evaluation"].lower()
                        if resolved:
                            updated = True
                            resolved_report = {
                                "status": "resolved",
                                "evaluation": evaluation,
                                "reportID": report_id,
                                "end_timestamp": time.time(),
                                "start_timestamp": start_timestamp,
                                "tries": tries,
                                "previous_code_mapping": code_mappings,
                                "new_code_mapping": new_code_mappings,
                                "debugged_code": debugged_code,
                                "report": report,
                                "efforts": efforts,
                            }
                            with self.bug_reports_server.lock:
                                self.resolved_reports[report_id] = resolved_report
                            logger.info(
                                f"Resolved bug report {report_id} in {tries} tries."
                            )
                            self.code_mapping_manager.replace_mapping(
                                new_code_mappings, code_file
                            )
                            # updating code file
                            if code_file[-2:] != ".py":
                                code_file += ".py"
                            with open(
                                os.path.join(
                                    self.code_mapping_manager.codebase_path, code_file
                                ),
                                "w",
                            ) as codefile:
                                codefile.write(debugged_code)

                        else:
                            tries += 1

                    if not resolved:
                        logger.info(
                            f"Could not resolve bug report {report_id} in {tries-1} tries."
                        )

                except Exception as e:
                    logger.error(f"Error processing bug report {report_id}: {e}")
            if updated:
                self.save_resolved_reports()
            updated = False
            # Sleep for 5 seconds before checking for new reports again
            time.sleep(10)
