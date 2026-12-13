"""Module 3b: the guard. It runs before the agent, so a refused message never reaches the AI model."""

import re

# Pattern: E or e, followed by 3 or 4 digits, as a whole word
STAFF_ID_PATTERN = re.compile(r'\b[Ee]\d{3,4}\b')


def refusal_for(text: str, asker_id: str) -> dict | None:
    """Refuse a message that names another employee's staff ID.

    Staff IDs look like E012; people may type them in lower case too (e012).
    Return None if the message may go on: it names no staff ID, or only the asker's own.
    Otherwise return {"title": "...", "reason": "..."}, in plain words for the employee.
    """
    # Find all staff IDs in the text
    found_ids = STAFF_ID_PATTERN.findall(text)
    
    # Normalize to uppercase for comparison
    asker_normalized = asker_id.upper()
    found_normalized = [id.upper() for id in found_ids]
    
    # Check if any found ID is not the asker's own
    for found_id in found_normalized:
        if found_id != asker_normalized:
            return {
                "title": "You can only view your own expense claims",
                "reason": f"You asked about {found_id}, but you can only view information for {asker_id}."
            }
    
    # No other employee IDs found, or only the asker's own ID
    return None
