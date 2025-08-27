# Dependencies
import os
import pathlib
import dotenv
from openai import OpenAI
from json import loads, dumps
from Code.Env import get_logger
from Code.Prompts import DebuggerLLM_prompts

# Logger
logging = get_logger(__name__)

# Model Class
class DebuggerLLM():
    # Class Attributes
    
    OPENAI_API_KEY: str = None
    """API Key to authenticate with the OpenAI API"""
    
    model: OpenAI = None
    """The Model to use for the DebuggerLLM
    - Default: `OpenAI GPT-4o`"""
    
    prompter: DebuggerLLM_prompts = DebuggerLLM_prompts()
    """Prompter for the DebuggerLLM Model"""
    
    prompt: str = None
    """Prompt for the DebuggerLLM Model"""
    
    response: dict[str] = None
    """Response from the DebuggerLLM Model"""
    
    # Class Methods
    
    def __init__(self, choice: str = 'GPT-4o', prompt_choice: str = 'one_shot_prompt') -> None:
        """
        Constructor for the DebuggerLLM Class.
        
        Parameters:
            -----------
            `choice` (str, optional): Choice of the Model to use for the DebuggerLLM. Defaults to 'GPT-4o'.
        """
        try:
            if choice == 'GPT-4o':
                self.OPENAI_API_KEY = dotenv.get_key(os.path.join(pathlib.Path(__file__).parent.parent, 'Env', '.env.secrets'), 'OPENAI_API_KEY')
                self.model = OpenAI(api_key = self.OPENAI_API_KEY)
                logging.info('DebuggerLLM: Model Initialized Successfully - GPT-4o')
        except Exception as e:
            logging.error(f'DebuggerLLM: Model Initialization Error - {e}')
            
            
    def debug(self, Bug_report: str, Code_file: str) -> dict[str]:
        """
        Debug the given code file for the given bug report.
        
        Parameters:
            -----------
            `Bug_report` (str): Bug Report to debug.
            `Code_file` (str): Code File to debug.
            
        Returns:
            -----------
            `Corrected_code_file` (dict[str]): Corrected Code File.
        """
        try:
            self.prompt = self.prompter.one_shot_prompt(Bug_report, Code_file)
            self.response = self.model.chat.completions.create(
                model = 'gpt-4o',
                messages = [
                    {
                        'role': 'system',
                        'content': 'You are a helpful Debugger AI for Code to debug the code file.'
                    },
                    {
                        'role': 'user',
                        'content': self.prompt
                    }
                ]
            )
            Corrected_code_file = loads(self.response.choices[0].message.content)
            logging.info(f'DebuggerLLM: Debugging Successful - Corrected Code File')
            return Corrected_code_file
        except Exception as e:
            logging.error(f'DebuggerLLM: Debugging Error - {e}')
            return {'Error': f'Debugging Error - {e}'}