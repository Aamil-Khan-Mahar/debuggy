class FinderLLM_prompts:
    """
    This class contains the prompts for the FinderLLM model in the DeBuggy system.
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
        - Provided a bug report (<bug_report>) that was received from a user and a JSON object that contains the code file descriptions (<Code_Mappings>).
        - Provide the code file name that is the best match for the bug report.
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
        Level 1 Fields: Filename, Reasoning, Confidence (Percentage), Confidence Reasoning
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
                                    num1: {
                                        description: "The first number to be added."
                                    },
                                    num2: {
                                        description: "The second number to be added."
                                    }
                                },
                                return_values: {
                                    sum: {
                                        description: "The sum of the two numbers."
                                    }
                                },
                                scope: "global"
                            }
                        }
                        
                    },
                    "Code2.py": {
                        "filename": "Code2.py", 
                        "description": "This code file contains the code for subtracting two numbers.",
                        "functions": {
                            "subtract_numbers": {
                                "description": "This function subtracts two numbers.",
                                "parameters": {
                                    "num1": {
                                        "description": "The first number to be subtracted."
                                    },
                                    "num2": {
                                        "description": "The second number to be subtracted."
                                    }
                                },
                                "return_values": {
                                    "difference": {
                                        "description": "The difference of the two numbers."
                                    }
                                },
                                "scope": "global"
                            }
                        }
                    },
                }
            }
            
            -- Expected Response --
            {
                "Filename": "Code1.py",
                "Reasoning": "The bug report mentions that the numbers are not being added correctly. Code1.py contains the code for adding two numbers.",
                "Confidence": 85,
                "Confidence Reasoning": "The function add_numbers in Code1.py is the best match for the bug report."
            }
            """
        )
        
    def one_shot_prompt(self, Bug_report: str, Code_Mappings: dict[str]) -> str:
        """
        Generate the One Shot Prompt for the FinderLLM model.
        
        Parameters:
            -----------
            `Bug_report`: str - The bug report provided by the user.
            `Code_Mappings`: dict[str] - The JSON object that contains the code file descriptions.
            
        Returns:
            -----------
            `Prompt`: str - The generated prompt for the FinderLLM model.
        """
        
        self.prompt = f"""
        {self.instructions}
        
        {self.examples[0]}
        
        <bug_report>
        {Bug_report}
        </bug_report>
        
        <Code_Mappings>
        {Code_Mappings}
        </Code_Mappings>
        
        {self.output_format}
        
        Provide the JSON Object for the given bug report and code mappings.
        Response:
        """
        return self.prompt