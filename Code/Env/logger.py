import logging
from colorama import Fore, Style
import inspect
from datetime import datetime
import os

# Define custom log level colors
LEVEL_COLORS = {
    "DEBUG": Fore.CYAN,
    "INFO": Fore.GREEN,
    "WARNING": Fore.YELLOW,
    "ERROR": Fore.RED,
    "CRITICAL": Fore.MAGENTA,
}

class ColorFormatter(logging.Formatter):
    """
    Custom log formatter with color-coded log levels and additional context
    like filename and line number.
    """
    def format(self, record) -> str:
        # Get the filename and line number where the log is called
        frame = inspect.currentframe()
        while frame and frame.f_code.co_filename == __file__:
            frame = frame.f_back
        record.filename = frame.f_code.co_filename if frame else "Unknown"

        # Add color to the log level name
        color = LEVEL_COLORS.get(record.levelname, "")
        reset = Style.RESET_ALL
        record.levelname = f"{color}{record.levelname}{reset}"

        # Fixed-width formatting with filename
        log_format = (
            f"%(levelname)-10s | %(asctime)-20s | %(message)s"
        )
        formatter = logging.Formatter(log_format)
        return formatter.format(record)

def get_logger(name: str, log_dir: str = "logs") -> logging.Logger:
    """
    Creates and returns a logger with the custom color formatter.

    Args:
        name (str): The name of the logger (usually `__name__`).
        log_dir (str): Directory to store log files. Default is 'logs'.

    Returns:
        logging.Logger: Configured logger instance.
    """
    logger = logging.getLogger(name)
    if not logger.hasHandlers():
        # Ensure log directory exists
        os.makedirs(log_dir, exist_ok=True)

        # Create a unique log file name based on the current datetime
        log_file = os.path.join(log_dir, f"log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log")

        # File handler (log to a file)
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(logging.Formatter(
            "%(levelname)-10s | %(asctime)-20s | %(message)s"
        ))

        # Stream handler (console output)
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(ColorFormatter())

        # Set logger level and add handlers
        logger.setLevel(logging.DEBUG)
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
    
    return logger