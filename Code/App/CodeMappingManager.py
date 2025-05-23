# Dependencies
from Code.Models import MappingLLM
import os
import json
from Code.Env import get_logger

# Logger
logger = get_logger(__name__)

# Mapping Manager class
class CodeMappingManager:
    """
    This class manages the code mapping process.
    It handles the mapping of codefiles into JSON objects.
    """
    def __init__(self, codebase_path: str, mappings_path: str, new_mappings_path: str):
        """
        Initializes the CodeMappingManager class.

        :param codebase_path: The path to the codebase directory.
        :type codebase_path: str
        :param mappings_path: The path to the existing mappings directory.
        :type mappings_path: str
        :param new_mappings_path: The path to the new mappings directory.
        :type new_mappings_path: str
        """
        self.codebase_path = codebase_path
        self.mappings_path = mappings_path
        self.new_mappings_path = new_mappings_path
        self.mapping_llm = MappingLLM()
        self.codefile_names = set() # Current file names in the codebase
        self.new_codefile_names = set() # New file names in the codebase - if any files are added/removed
        self.current_code_mappings = {}
        self.new_code_mappings = {}
        self.unmapped_files = set() # Files that are not mapped yet
        self.mapped_files = set() # Files that are already mapped
        self.codefile_names = set([f.split('.')[0] for f in os.listdir(self.codebase_path) if f.endswith('.py') and f != '__init__.py'])
        
    def load_mappings(self):
        """
        Load the existing mappings from the mappings directory.
        """
        try:
            for filename in os.listdir(self.mappings_path):
                if filename.endswith(".json"):
                    with open(os.path.join(self.mappings_path, filename), 'r') as json_file:
                        self.current_code_mappings[filename.split('.')[0]] = json.load(json_file)
            self.mapped_files = set(self.current_code_mappings.keys())
            self.unmapped = self.codefile_names - self.mapped_files
            logger.info(f"Mappings loaded successfully. {len(self.mapped_files)} files mapped, {len(self.unmapped_files)} files unmapped.")
        except Exception as e:
            logger.error(f"Error loading mappings: {e}")
        
    def update_mappings(self):
        """
        Update the mappings with the new code files.
        """
        try:
            for filename in self.unmapped_files:
                filepath = os.path.join(self.mappings_path, filename + '.json')
                codefile = os.path.join(self.codebase_path, filename + '.py')
                with open(codefile, 'r') as f:
                    code = f.read()
                if filename not in self.current_code_mappings:
                    self.current_code_mappings[filename] = self.mapping_llm.map_code(code)
                with open(filepath, 'w') as json_file:
                    json.dump(self.current_code_mappings[filename], json_file, indent=4)
                self.mapped_files.add(filename)
                self.unmapped_files.remove(filename)
                logger.info(f"Mapping updated for {filename}.")
        except Exception as e:
            logger.error(f"Error updating mappings: {e}")
        
    def save_mappings(self):
        """
        Save the current mappings to the mappings directory.
        """
        try:
            for filename, mapping in self.current_code_mappings.items():
                filepath = os.path.join(self.mappings_path, filename + '.json')
                with open(filepath, 'w') as json_file:
                    json.dump(mapping, json_file, indent=4)
            logger.info(f"Mappings saved successfully. {len(self.current_code_mappings)} files mapped.")
        except Exception as e:
            logger.error(f"Error saving mappings: {e}")
            
    def replace_mapping(self, new_mapping: dict, filename: str):
        """
        Replace the mapping of a specific file with a new mapping.
        
        :param new_mapping: The new mapping to be replaced.
        :type new_mapping: dict
        :param filename: The name of the file to be replaced.
        :type filename: str
        """
        try:
            if filename in self.current_code_mappings:
                self.current_code_mappings[filename] = new_mapping
                filepath = os.path.join(self.mappings_path, filename + '.json')
                with open(filepath, 'w') as json_file:
                    json.dump(new_mapping, json_file, indent=4)
                logger.info(f"Mapping replaced for {filename}.")
            else:
                logger.warning(f"File {filename} not found in current mappings.")
        except Exception as e:
            logger.error(f"Error replacing mapping: {e}")