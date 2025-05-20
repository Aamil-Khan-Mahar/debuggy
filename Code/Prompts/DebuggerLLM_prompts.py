class DebuggerLLM_prompts():
    """
    This class contains the prompts for the DebuggerLLM Model.
    - Scalable amd Modular.
    - Easy to maintain.
    - Easy to add new prompts.
    - Edits and returns the prompts correctly.
    --------
    **Current Prompts:**
    1. ONE_SHOT_PROMPT: One Shot Example Prompt, output in `JSON format`.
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
        - Provided a bug report (<bug_report>) that was received from a user and a code file (<Code_file>).
        - Provide the corrected code file.
        - Do not remove any code from the code file just comment it out and add the corrected Lines.
        - Add # Fixed Comments above the lines that were fixed.
        - Follow the expected response format (JSON Object) strictly.
        - Do not include any code snippet.
        - Do not include any examples.
        - Do not include (```python ... ```) or (```json ... ```) in the response.
        - Make sure to provide a JSON Object that can be loaded using `json.loads()`.
        """
        
        self.output_format = """
        Output Format:
        JSON Object (DO NOT ADD ```json ... ```):
        Level 1 Fields: Corrected_code_file
        """
        
        self.examples = []
        
        self.examples.append(
            """
            Example:
            - Bug Report: "The numbers are not being added correctly."
            - Code File: {
                class Math():
                    def __init__(self):
                        pass
                        
                    def add(self, a, b):
                        return a - b
                         
                    def subtract(self, aa, b):
                        return a - b
            }
            - Corrected Code File: {
                class Math():
                    def __init__(self):
                        pass
                        
                    def add(self, a, b):
                        # Fixed the bug here by changing the operator from - to +
                        # Previous Line: return a - b
                        return a + b
                        
                    # Fixed the bug here by changing parameter from aa to a 
                    # Previous Line: def subtract(self, aa, b):
                    def subtract(self, a, b):
                        return a - b
                    }
            """
        )
        
    def one_shot_prompt(self, Bug_report: str, Code_file: str) -> str:
        """
        One Shot Example Prompt for the DebuggerLLM Model.
        
        Parameters:
            -----------
            `Bug_report` (str): Bug Report to debug.
            `Code_file` (str): Code File to debug.
            
        Returns:
            -----------
            `Prompt` str: One Shot Example Prompt for the DebuggerLLM Model.
        """
        self.prompt = f"""
        {self.instructions}
        
        {self.examples[0]}
        
        <bug_report>
        {Bug_report}
        </bug_report>
        
        <code_file>
        {Code_file}
        </code_file>
        
        {self.output_format}
        
        Provide the code file with the bugs in the file fixed and comments above the lines that were fixed, telling what was fixed.
        Response:
        """
        return self.prompt