import logging
from scanner.base import BaseScanner, NucleiStyleScanner
# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def get_scanner(file_name: str, content: dict):
    """
    Determines the type of scanner to use based on the file content and name.
    
    Args:
        file_name (str): The name of the template file.
        content (dict): The parsed content of the YAML file.
        
    Returns:
        A scanner object (e.g., NucleiStyleScanner) or None if the format is unknown.
    """
    # Simple logic to determine scanner type. You would expand this with
    # more complex checks based on the YAML structure.
    if "nuclei-templates" in file_name and content.get("id"):
        logging.info(f"Using Nuclei-style scanner for {file_name}")
        return NucleiStyleScanner(file_name, content)
    
    # Add more scanner types here
    # elif "custom-template" in file_name:
    #     return CustomScanner(file_name, content)
    
    else:
        logging.warning(f"Unknown scanner format for {file_name}")
        return None

def is_false_positive(scan_result: dict) -> bool:
    """
    Checks if a scan result is a false positive based on a set of rules.
    
    Args:
        scan_result (dict): The result from a completed scan.
        
    Returns:
        bool: True if the result is a false positive, False otherwise.
    """
    # This is placeholder logic. Implement your specific rules here.
    # For example, check for specific keywords, headers, or response codes.
    
    # Example 1: Check for a keyword in the description.
    description = scan_result.get('description', '').lower()
    if "informational" in description:
        return True
    
    # Example 2: Check for a specific status code that's often a false positive.
    status_code = scan_result.get('status_code')
    if status_code == 404:
        return True
        
    # If none of the false positive rules are triggered, it's a valid finding.
    return False