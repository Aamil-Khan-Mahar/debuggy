# Dependencies
import os
import pathlib
import dotenv
from openai import OpenAI
from json import loads, dumps
from Code.Env import get_logger
from Code.Prompts import FinderLLM_prompts

# Logger
logging = get_logger(__name__)

# Model Class
class FinderLLM():
    # Class Attributes
    
    OPENAI_API_KEY: str = None
    """API Key to authenticate with the OpenAI API"""
    
    model: OpenAI = None
    """The Model to use for the FinderLLM
    - Default: `OpenAI GPT-4o`"""
    
    prompter: FinderLLM_prompts = FinderLLM_prompts()
    """Prompter for the FinderLLM Model"""
    
    prompt: str = None
    """Prompt for the FinderLLM Model"""
    
    response: dict[str] = None
    """Response from the FinderLLM Model"""
    
    # Class Methods
    
    def __init__(self, choice: str = 'GPT-4o', prompt_choice: str = 'one_shot_prompt') -> None:
        """
        Constructor for the FinderLLM Class.
        
        Parameters:
            -----------
            `choice` (str, optional): Choice of the Model to use for the FinderLLM. Defaults to 'GPT-4o'.
        """
        try:
            if choice == 'GPT-4o':
                self.OPENAI_API_KEY = dotenv.get_key(os.path.join(pathlib.Path(__file__).parent.parent, 'Env', '.env.secrets'), 'OPENAI_API_KEY')
                self.model = OpenAI(api_key = self.OPENAI_API_KEY)
                logging.info('FinderLLM: Model Initialized Successfully - GPT-4o')
        except Exception as e:
            logging.error(f'FinderLLM: Model Initialization Error - {e}')
            
            
    def find(self, Bug_report: str, Code_Mappings: dict[str]) -> dict[str]:
        """
        Find the best matching code file for the given bug report.
        
        Parameters:
            -----------
            `Bug_report` (str): Bug Report to match.
            `Code_Mappings` (dict[str]): Code Mappings to match.
            
        Returns:
            -----------
            `Code Filename` (dict[str]): JSON Object of the Code Filename.
        """
        try:
            self.prompt = self.prompter.one_shot_prompt(Bug_report, Code_Mappings)
            self.response = self.model.chat.completions.create(
                model = 'gpt-4o',
                messages = [
                    {
                        'role': 'system',
                        'content': 'You are a helpful Finder AI for Code to find the best matching code file.'
                    },
                    {
                        'role': 'user',
                        'content': self.prompt
                    }
                ]
            )
            Code_Filename = loads(self.response.choices[0].message.content)
            logging.info('FinderLLM: Finding Successful - Code Filename')
            return Code_Filename
        except Exception as e:
            logging.error(f'FinderLLM: Finding Error - {e}')
            return {'Error': f'Finding Error - {e}'}