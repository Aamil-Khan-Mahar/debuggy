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
from Code.Listeners import EmailListener

class EmailServer(threading.Thread):
    """
    This class wraps the EmailListener and runs it in a separate thread to avoid any blocking issues.
    """
    def __init__ (self):
        """
        Initialize the EmailServer with the given token and channel ID.
        """
        super().__init__()
        self.email_thread = None
        
    def run(self):
        """
        Start the EmailListener in a separate thread.
        """
        self.email_thread = subprocess.Popen(
            ["python", os.path.join(pathlib.Path(__file__).parent.parent, 'Listeners', 'EmailListener.py')],
            stdout=subprocess.DEVNULL
        )
        logger.info("EmailListener started in a separate thread.")