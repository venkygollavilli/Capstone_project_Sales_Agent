# src/agent/utils.py
import json
import re
from typing import Any, Dict

def safe_parse_json(text: str) -> Dict[str, Any]:
    """
    Extracts the first JSON object from a text string and parses it safely.
    If parsing fails, returns an empty dictionary {}.
    """

    if not text:
        return {}

    # Look for a JSON object {...}
    match = re.search(r"\{.*\}", text, flags=re.DOTALL)
    if not match:
        # Try direct JSON parse
        try:
            return json.loads(text)
        except:
            return {}

    json_str = match.group(0)

    # Try parsing normally
    try:
        return json.loads(json_str)
    except:
        # Some models use single quotes; try fixing them
        try:
            json_str_fixed = json_str.replace("'", '"')
            return json.loads(json_str_fixed)
        except:
            return {}
