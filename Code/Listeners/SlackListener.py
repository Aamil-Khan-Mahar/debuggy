import os
import socket
import dotenv
import pathlib
from flask import Flask
from slackeventsapi import SlackEventAdapter
from slack_sdk import WebClient
from json import dumps
import time
from ..Env import get_logger
import threading

# Initialize custom logger
logger = get_logger(__name__)


class SlackListener:
    # Class Attributes

    reports: list[dict[str]] = []
    """List of all `bug reports` that have been received through `Slack`"""

    new_reports: list[dict[str]] = []
    """List of all `bug reports` that have bejen received through `Slack` since the last check"""

    reportID: int | None = None
    """Unique ID for each `bug report`
    Format: `Slack-{reportID}`"""

    slack_token: str = ""
    """Token to authenticate with the Slack API"""

    signing_secret: str = ""
    """Secret key to verify incoming requests from Slack"""

    app: Flask = None
    """Flask application to run the SlackListener"""

    slack_event_adapter: SlackEventAdapter = None
    """Adapter to handle Slack events"""

    client: WebClient = None
    """Client to interact with the Slack API"""

    bot_id: str = ""
    """ID of the bot user"""

    report_channel_id: str = "C085V73MD97"
    """ID of the channel to monitor for bug reports"""

    # Class Methods

    def __init__(
        self,
        env_path: str = os.path.join(
            pathlib.Path(__file__).parent.parent, "Env", ".env.secrets"
        ),
    ) -> None:
        """
        Constructor for the SlackListener class.

        Args:
            env_path (str, optional): Path (Relative to Code Folder) to the `.env` file containing the Slack credentials `(SLACK_TOKEN, SLACK_SIGNING_SECRET -> Case Sensitive)` Defaults to `./Code/Env/.env.secrets`.
        """
        try:
            self.slack_token = dotenv.get_key(env_path, "SLACK_TOKEN")
            self.signing_secret = dotenv.get_key(env_path, "SLACK_SIGNING_SECRET")
            if not self.slack_token or not self.signing_secret:
                logger.error(
                    "SlackListener: Slack credentials (SLACK_TOKEN or SLACK_SIGNING_SECRET) are missing."
                )
                raise ValueError(
                    "Slack credentials (SLACK_TOKEN or SLACK_SIGNING_SECRET) are missing."
                )
            self.app = Flask(__name__)
            self.slack_event_adapter = SlackEventAdapter(
                self.signing_secret, "/slack/events", self.app
            )
            self.client = WebClient(token=self.slack_token)
            self.bot_id = self.client.api_call("auth.test")["user_id"]
            self.reportID = 1
            logger.info("SlackListener: Initialized SlackListener.")
            # Event listener for Slack messages
            self.slack_event_adapter.on("message")(self.handle_message)
        except Exception as e:
            logger.error(f"SlackListener: Initialization Error - {e}")

    def handle_message(self, payload) -> None:
        """
        Handle incoming message events.

        Args:
            payload (dict): Event payload from Slack.
        """
        try:
            event = payload.get("event", {})
            channel_id = event.get("channel")
            user_id = event.get("user")
            text = event.get("text")
            # Only process messages from the #report channel
            if user_id != self.bot_id and channel_id == self.report_channel_id:
                report = {
                    "user_id": user_id,
                    "channel_id": channel_id,
                    "text": text,
                    "reportID": f"Slack-{self.reportID}",
                    "timestamp": time.time(),
                }
                self.reports.append(report)
                self.new_reports.append(report)
                self.reportID += 1
                logger.info(
                    f"SlackListener: New report received => {report['reportID']} - "
                    f"{report['user_id']} - {report['text']}"
                )
        except Exception as e:
            logger.error(f"SlackListener: Error while handling message - {e}")

    def send_reports_to_receiver(self) -> None:
        """
        Send new bug reports to the receiver (`LLM_Thread`).
        - Converts the list of `new_reports` to a JSON string and clears the list.
        - Sends the JSON string to the main thread using a dedicated socket.
        - Sends to port `4090`.
        """
        try:
            if self.new_reports:
                new_reports_json = {"reports": self.new_reports}
                new_reports_json_str = dumps(new_reports_json)
                self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                # Dedicated port for receiving reports from SlackListener
                self.sock.connect(("127.0.0.1", 4090))
                self.sock.sendall(new_reports_json_str.encode())
                self.sock.close()
                self.new_reports = []
                logger.info("SlackListener: New reports sent to main thread.")
        except Exception as e:
            logger.error(f"SlackListener: Error while sending reports - {e}")

    def start(self, debug=False) -> None:
        """
        Start the SlackListener.

        Args:
            debug (bool, optional): Enable debug mode for the Flask application. Defaults to `False`.
        """
        try:
            logger.info("SlackListener: Starting SlackListener.")
            flask_thread = threading.Thread(
                target=self.app.run, kwargs={"debug": debug, "port": 8005}
            )
            flask_thread.start()
            while True:
                if len(self.new_reports) > 0:
                    logger.info(
                        f"SlackListener: Sending {len(self.new_reports)} new reports to main thread."
                    )
                    self.send_reports_to_receiver()
                time.sleep(15)
        except Exception as e:
            logger.error(f"SlackListener: Connection Error - {e}")


if __name__ == "__main__":
    listener = SlackListener()
    listener.start()
