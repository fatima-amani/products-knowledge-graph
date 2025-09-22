import re

def clean_row(row: dict) -> dict:
    """Remove keys with empty list or 'not available' values,
    and convert semi-colon or comma list strings into Python lists."""
    
    new_row = {}
    
    for k, v in row.items():
        # Skip empty lists
        if isinstance(v, list) and len(v) == 0:
            continue
        
        # Handle string values
        if isinstance(v, str):
            v_stripped = v.strip()
            
            # Skip 'not available' or empty list strings
            if v_stripped.lower() == "not available" or v_stripped in ("[]", ""):
                continue
            
            # Convert strings that look like lists
            if v_stripped.startswith("[") and v_stripped.endswith("]"):
                inner = v_stripped[1:-1].strip()
                if inner:
                    # Split by ';' or ',' and strip quotes and whitespace
                    v = [re.sub(r"^'+|'+$", "", x.strip()) for x in re.split(r"[;,]", inner) if x.strip()]
                else:
                    continue  # empty list, skip
        
        # Skip empty lists after parsing
        if isinstance(v, list) and len(v) == 0:
            continue
        
        new_row[k] = v
    
    return new_row