# Dependencies
import os
import dotenv
from openai import OpenAI
from json import loads, dumps
from Code.Env import get_logger
from Code.Prompts import MappingLLM_Prompts

# Logger
logging = get_logger(__name__)

# Model Class
class MappingLLM():
    # Class Attributes
    
    OPENAI_API_KEY: str = None
    """API Key to authenticate with the OpenAI API"""
    
    model: OpenAI = None
    """The Model to use for the MappingLLM
    - Default: `OpenAI GPT-4o`"""
    
    prompter: MappingLLM_Prompts = MappingLLM_Prompts()
    """Prompter for the MappingLLM Model"""
    
    prompt: str = None
    """Prompt for the MappingLLM Model"""
    
    response: dict[str] = None
    """Response from the MappingLLM Model"""
    
    # Class Methods
    
    def __init__(self, choice: str = 'GPT-4o', prompt_choice: str = 'one_shot_prompt') -> None:
        """
        Constructor for the MappingLLM Class.
        
        Args:
            choice (str, optional): Choice of the Model to use for the MappingLLM. Defaults to 'GPT-4o'.
        """
        try:
            if choice == 'GPT-4o':
                self.OPENAI_API_KEY = dotenv.get_key('./Code/Env/.env.secrets', 'OPENAI_API_KEY')
                self.model = OpenAI(api_key = self.OPENAI_API_KEY)
                logging.info('MappingLLM: Model Initialized Successfully - GPT-4o')
        except Exception as e:
            logging.error(f'MappingLLM: Model Initialization Error - {e}')
            
            
    def map(self, Code: str) -> dict[str]:
        """
        Map the given code to a JSON Object.
        
        Args:
            Code (str): Code to map.
        
        Returns:
            dict[str]: Mapped JSON Object.
        """
        try:
            self.prompt = self.prompter.one_shot_prompt(Code)
            self.response = self.model.chat.completions.create(
                model = 'gpt-4o',
                messages = [
                    {
                        'role': 'system',
                        'content': 'You are a helpful Mapping AI for Code to create JSON Object.'
                    },
                    {
                        'role': 'user',
                        'content': self.prompt
                    }
                ]
            )
            logging.info('MappingLLM: Mapping Successful - JSON Object')
            return loads(self.response.choices[0].message.content)
        except Exception as e:
            logging.error(f'MappingLLM: Mapping Error - {e}')
            return {'Error': f'Mapping Error - {e}'}
            
            
if __name__ == '__main__':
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
    
    print(dumps(mapping.map(code),indent=4))

    