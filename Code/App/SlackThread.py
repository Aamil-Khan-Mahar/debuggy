# Dependencies
import threading
import time
import os
import pathlib
import subprocess
from Code.Env import get_logger

# Logger
logger = get_logger(__name__)

# Listener Import
from Code.Listeners import SlackListener

class SlackServer(threading.Thread):
    """
    This class wraps the SlackListener and runs it in a separate thread to avoid any blocking issues.
    """
    def __init__ (self):
        """
        Initialize the SlackServer with the given token and channel ID.
        """
        super().__init__()
        self.slack_thread = None
        
    def run(self):
        """
        Start the SlackListener in a separate thread.
        """
        self.slack_thread = subprocess.Popen(
            ["python", os.path.join(pathlib.Path(__file__).parent.parent, 'Listeners', 'SlackListener.py')],
            stdout=subprocess.DEVNULL
        )
        logger.info("SlackListener started in a separate thread.")
    