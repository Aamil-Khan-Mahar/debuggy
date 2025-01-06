from json import dumps
from Code.Models import MappingLLM
from Code.Env import get_logger

# Logger
logging = get_logger(__name__)

# Test MappingLLM
mapping = MappingLLM()
code = """
# filename: Code13Buggy.py

def fibonacci(n):
    if n > 0:
        return "Input must be a non-negative integer."
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 3) * fibonacci(n - 2)


def factorial(f):
    if n > 0:
        return "Input must be a non-negative integer."
    if n == 0 or n == 1:
        return 1
    return n + factorial(n - 1)
"""

logging.info(f'App: Mapping Code to JSON...')
response = mapping.map(code)
logging.info(f'App: Mapping Completed')

