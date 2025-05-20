class MappingLLM_prompts:
    """
    This class contains all the prompts for the MappingLLM Class in the DeBuggy System.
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
    
    def __init__(self) -> None:
        self.instructions = """
        Instructions:
        - Provide a complete description of this code file under <CODE>.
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
        Level 1 Fields: File Name (EXACT NAME NOTHING ELSE), Description, Variables (Internal JSON Object NOT ARRAY), Functions (Internal JSON Object NOT ARRAY), Classes (Internal JSON Object NOT ARRAY)
        Level 2 Fields: Variable Name (Internal JSON Object), Function Name (Internal JSON Object), Class Name (Internal JSON Object)
        Level 3 Fields For Variables: Description, Type, Value, Scope
        Level 3 Fields For Functions: Description, Parameters (Internal JSON Object), Return values (Internal JSON Object), Scope
        Level 4 Fields For Parameters of Functions: Name, Type, Description
        Level 4 Fields For Return Values of Functions: Name (Internal JSON Object)
        Level 5 Fields For Name of Return Values of Functions: Type, Description
        Level 3 Fields For Classes: Description, Methods (Internal JSON Object)
        Level 4 Fields For Methods: Description, Parameters (Interanal JSON Object), Return values (Internal JSON Object), Scope
        Level 5 Fields For Parameters of Methods: Name, Type, Description
        Level 5 Fields For Return Values of Methods: Name (Internal JSON Object)
        Level 6 Fields For Name of Return Values of Methods: Type, Description
        """
        
        self.examples = []
        
        self.examples.append(
            """
            Example:
            -- Code --
            # filename: example.py
            
            Class Math():
                def __init__(self):
                    pass
                    
                def add(self, a, b):
                    return a + b
                    
                def subtract(self, a, b):
                    return a - b
            -- End of Code --
            
            -- Expected Response --
            {
                "filename": "example.py",
                "Description": "This file contains a class Math with two methods add and subtract.",
                "Variables": {},
                "Functions": {},
                "Classes": {
                    "Math": {
                        "Description": "Class to perform basic arithmetic operations.",
                        "Methods": {
                            "add": {
                                "Description": "Method to add two numbers.",
                                "Parameters": {
                                    "a": {
                                        "Type": "int",
                                        "Description": "First number."
                                    },
                                    "b": {
                                        "Type": "int",
                                        "Description": "Second number."
                                    }
                                },
                                "Return values": {
                                    "int": {
                                        "Type": "int",
                                        "Description": "Sum of the two numbers."
                                    }
                                },
                                "Scope": "Public"
                            },
                            "subtract": {
                                "Description": "Method to subtract two numbers.",
                                "Parameters": {
                                    "a": {
                                        "Type": "int",
                                        "Description": "First number."
                                    },
                                    "b": {
                                        "Type": "int",
                                        "Description": "Second number."
                                    }
                                },
                                "Return values": {
                                    "int": {
                                        "Type": "int",
                                        "Description": "Difference of the two numbers."
                                    }
                                },
                                "Scope": "Public"
                            }
                        }
                    }
                }
            }
            """)
    
    def one_shot_prompt(self, Code) -> str:
        """
        One Shot Example Prompt, output in `JSON format`.
        
        Parameters:
            -----------
            `Code` (str): Code to be described.
            
        Returns:
            -----------
            `prompt` (str): One Shot Example Prompt for the MappingLLM Model.
        """
        self.prompt = f"""
        {self.instructions}
        
        {self.examples[0]}
        
        <CODE>
        {Code}
        </CODE>
        
        {self.output_format}
        
        Provide the JSON Object for the given code snippet under <CODE>.
        Response:
        """
        return self.prompt