# Dependencies
import threading
import socket
from queue import Queue
from Code.Env import get_logger
import json
import os
import pathlib

# Logger
logger = get_logger(__name__)

# BugReportsThread class


class BugReportsThread(threading.Thread):
    """
    This class collects the bug reports from the Slack and Email channels.
    It runs in a separate thread and listens for incoming messages.
    When a message is received, it processes the message and sends it to the resolver.
    """

    def __init__(self, email_port_number: int, slack_port_number: int):
        """
        Initializes the BugReportsThread class.

        :param email_port_number: The port number for the email server to listen on.
        :type email_port_number: int
        :param slack_port_number: The port number for the Slack server to listen on.
        :type slack_port_number: int
        """
        super().__init__()
        self.email_port_number = email_port_number
        self.slack_port_number = slack_port_number
        self.email_server = None
        self.slack_server = None
        self.email_reports = Queue()
        self.slack_reports = Queue()
        self.email_reports_IDs = set()
        self.slack_reports_IDs = set()
        self.lock = threading.Lock()

    def setup_socket(self, port_number: int):
        """
        Sets up a socket server to listen for incoming messages.

        :param port_number: The port number for the server to listen on.
        :type port_number: int
        :return: The socket server object.
        """
        try:
            server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            server.bind(("localhost", port_number))
            server.listen(5)
            logger.info(f"Listening on port {port_number}")
            return server
        except socket.error as e:
            logger.error(f"Error setting up socket: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            return None

    def handle_connections(self, server: socket.socket, queue: Queue, report_IDs: set):
        """
        Handles incoming connections and processes the messages.

        :param server: The socket server object.
        :type server: socket.socket
        :param queue: The queue to store the reports.
        :type queue: Queue
        :param report_IDs: The set to store the report IDs.
        :type report_IDs: set
        """
        if not server:
            logger.error("Server is not set up properly.")
            return

        while True:
            try:
                connection, addr = server.accept()
                logger.info(f"Connection from {addr}")
                data = connection.recv(1024).decode("utf-8")
                self.process_report(data, queue, report_IDs)
                connection.close()
            except socket.error as e:
                logger.error(f"Socket error: {e}")
            except Exception as e:
                logger.error(f"Unexpected error: {e}")

    def process_report(self, data: str, queue: Queue, report_IDs: set):
        """
        Processes the incoming report and adds it to the queue if it's not a duplicate.

        :param data: The incoming report data.
        :type data: str
        :param queue: The queue to store the reports.
        :type queue: Queue
        :param report_IDs: The set to store the report IDs.
        :type report_IDs: set
        """
        try:
            reports = json.loads(data)
            with self.lock:
                for report in reports.get("reports", []):
                    report_id = report.get("reportID")
                    if report_id not in report_IDs:
                        queue.put(report)
                        with open(
                            os.path.join(
                                pathlib.Path(__file__).parent.parent,
                                "Data",
                                "BugReports.json",
                            ),
                            "r",
                        ) as f:
                            existing_reports = json.load(f)
                        existing_reports[report_id] = report
                        with open(
                            os.path.join(
                                pathlib.Path(__file__).parent.parent,
                                "Data",
                                "BugReports.json",
                            ),
                            "w",
                        ) as f:
                            json.dump(existing_reports, f, indent=4)
                        report_IDs.add(report_id)
                        logger.info(f"New report added: {report}")
                    else:
                        logger.info(f"Duplicate report ignored: {report_id}")
        except json.JSONDecodeError as e:
            logger.error(f"JSON decode error: {e}")
        except Exception as e:
            logger.error(f"Unexpected error while processing report: {e}")

    def run(self):
        """
        The main method that runs the thread.
        It sets up the socket servers for email and Slack, and starts handling connections.
        """
        try:
            self.email_server = self.setup_socket(self.email_port_number)
            self.slack_server = self.setup_socket(self.slack_port_number)

            if self.email_server:
                email_thread = threading.Thread(
                    target=self.handle_connections,
                    args=(
                        self.email_server,
                        self.email_reports,
                        self.email_reports_IDs,
                    ),
                )
                email_thread.start()

            if self.slack_server:
                slack_thread = threading.Thread(
                    target=self.handle_connections,
                    args=(
                        self.slack_server,
                        self.slack_reports,
                        self.slack_reports_IDs,
                    ),
                )
                slack_thread.start()

            email_thread.join()
            slack_thread.join()
        except Exception as e:
            logger.error(f"Error in BugReportsThread: {e}")
