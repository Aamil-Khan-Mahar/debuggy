# Dependencies
import os
import pathlib
import dotenv
from openai import OpenAI
from json import loads
from Code.Env import get_logger
from Code.Prompts import TesterLLM_prompts
from Code.Models import MappingLLM

# Logger
logging = get_logger(__name__)

# Model Class


class TesterLLM:
    # Class Attributes

    OPENAI_API_KEY: str = None
    """API Key to authenticate with the OpenAI API"""

    model: OpenAI = None
    """The Model to use for the TesterLLM
    - Default: `OpenAI GPT-4o`"""

    prompter: TesterLLM_prompts = TesterLLM_prompts()
    """Prompter for the TesterLLM Model"""

    prompt: str = None
    """Prompt for the TesterLLM Model"""

    response: dict[str] = None
    """Response from the TesterLLM Model"""

    # Class Methods

    def __init__(
        self, choice: str = "GPT-4o", prompt_choice: str = "one_shot_prompt"
    ) -> None:
        """
        Constructor for the TesterLLM Class.

        Parameters:
            -----------
            `choice` (str, optional): Choice of the Model to use for the TesterLLM. Defaults to 'GPT-4o'.
        """
        try:
            if choice == "GPT-4o":
                self.OPENAI_API_KEY = dotenv.get_key(
                    os.path.join(
                        pathlib.Path(__file__).parent.parent, "Env", ".env.secrets"
                    ),
                    "OPENAI_API_KEY",
                )
                self.model = OpenAI(api_key=self.OPENAI_API_KEY)
                logging.info("TesterLLM: Model Initialized Successfully - GPT-4o")
        except Exception as e:
            logging.error(f"TesterLLM: Model Initialization Error - {e}")

    def test(
        self, Bug_report: str, Code_Mappings: dict[str], New_Code_File: str
    ) -> tuple[dict[str], dict[str]]:
        """
        Test the given new code file for the given bug report.

        Parameters:
            -----------
            `Bug_report` (str): Bug Report to test.
            `Code_Mappings` (dict[str]): Code Mappings to test.
            `New_Code_File` (str): New Code File to test.

        Returns:
            -----------
            `tuple`:
                1. `Evaluation` (dict[str]): JSON Object of the Evaluation Result.
                2. `New_Code_Mappings` (dict[str]): JSON Object of the New Code Mappings.
        """
        try:
            MappingLLM_Instance = MappingLLM()
            New_Code_Mappings = MappingLLM_Instance.map(New_Code_File)
            self.prompt = self.prompter.one_shot_prompt(
                Bug_report, Code_Mappings, New_Code_Mappings, New_Code_File
            )
            self.response = self.model.chat(
                model="gpt-4o",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a code tester. Your task is to evaluate the given code file for the given bug report.",
                    },
                    {"role": "user", "content": self.prompt},
                ],
            )
            Evaluation = loads(self.response.choices[0].message.content)
            logging.info("TesterLLM: Testing Successful - Evaluation Result")
            return Evaluation, New_Code_Mappings
        except Exception as e:
            logging.error(f"TesterLLM: Testing Error - {e}")
            return {"Error": f"Testing Error - {e}"}
