class TesterLLM_prompts():
    """
    This class contains the prompts for the TesterLLM model.
    - Scalable and Modular.
    - Easy to maintain.
    - Easy to add new prompts.
    - Edits and returns the prompts correctly.
    ----------
    **Current Prompts:**
    1. `ONE_SHOT_PROMPT`: One Shot Example Prompt, output in `JSON format`.
    """
    
    # Class Attributes
    
    instructions: str = None
    """Instructions or restrictions for the LLM Model."""
    
    output_format: str = None
    """Output format of the LLM Model."""
    
    examples: list[str] = None
    """Examples for the LLM Model."""
    
    prompt: str = None
    """Prompt for the LLM Model."""
    
    # Class Methods
    
    def __init__(self):
        self.instructions = """
        Instructions:
        - Provided the following objects: Bug Report, Code Mappings for the Debugged Code, Code Mappings for the New Code, and the New Code File.
        - Your task is to compare the Code Mappings for the Debugged Code with the Code Mappings for the New Code to evaluate if the New Code File is Correct in terms of its workings.
        - Follow the expected response format (JSON Object) strictly.
        - Do not include any code snippet.
        - Do not include any comments.
        - Do not include any examples.
        - Do not include (```python ... ```) or (```json ... ```) in the response.
        - Make sure to provide a JSON Object that can be loaded using `json.loads()`.
        """
        self.output_format = """
        Output Format:
        JSON Object (DO NOT ADD ```json ... ```):
        Level 1 Fields: Evaluation, Reason
        """
        
        self.examples = []
        
        self.examples.append(
            """
            Example:
            - Bug Report: "The numbers are not being added correctly."
            - Code Mappings: {
                {
                    "Code1.py": {
                        filename: "Code1.py",
                        description: "This code file contains the code for adding two numbers.",
                        functions: {
                            add_numbers: {
                                description: "This function adds two numbers.",
                                parameters: {
                                    a: "First number",
                                    b: "Second number"
                                }
                            }
                        }
                    }
                }
            }
            - New Code Mappings: {
                {
                    "Code2.py": {
                        filename: "Code2.py",
                        description: "This code file contains the code for adding two numbers.",
                        functions: {
                            add_numbers: {
                                description: "This function adds two numbers.",
                                parameters: {
                                    a: "First number",
                                    b: "Second number"
                                }
                            }
                        }
                    }
                }
            }
            - New Code File:
            def add_numbers(a, b):
                return a + b
                
            - Expected Response:
            {
                "Evaluation": "True",
                "Reason": "The new code file correctly implements the function to add two numbers as per the code mappings."
            }
            """
        )
        
    def one_shot_prompt(self, Bug_report: str, Code_mappings: dict[str], New_code_mappings: dict[str], New_code_file: dict[str]) -> str:
        """
        One Shot Example Prompt for the TesterLLM Model.
        
        Parameters:
            -----------
            `Bug_report` (str): Bug Report to debug.
            `Code_mappings` (str): Code Mappings for the Debugged Code.
            `New_code_mappings` (str): Code Mappings for the New Code.
            `New_code_file` (str): New Code File to debug.
            
        Returns:
            -----------
            `prompt` str: One Shot Example Prompt for the TesterLLM Model.
        """
        
        self.prompt = f"""
        {self.instructions}
        
        {self.output_format}
        
        {self.examples[0]}
        
        <bug_report>
        {Bug_report}
        </bug_report>
        
        <code_mappings>
        {Code_mappings}
        </code_mappings>
        
        <new_code_mappings>
        {New_code_mappings}
        </new_code_mappings>
        
        <new_code_file>
        {New_code_file}
        </new_code_file>
        
        {self.output_format}
        Provide the JSON Object for the given bug report and code mappings.
        Response:
        """
        return self.prompt
                
        
        
        
        