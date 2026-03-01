from urllib.parse import urlencode

# BASE_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"

def format_id(ids):
    if isinstance(ids, int):
        # Single integer ID, convert to string
        return str(ids)
    
    if isinstance(ids, str):
        # One or more IDs joined by commas, split and strip 
        return ",".join(id.strip() for id in ids.split(","))
    
    # Assuming it's an iterable of IDs, convert each to string and join with commas
    return ",".join(map(str, ids))

def _construct_params(params, tool=None, email=None, api_key=None, join_ids=True): 
    if params is None:
        params = {}
    else:
        params = params.copy()  # Make a copy to avoid modifying the original

    params.setdefault("tool", tool)
    params.setdefault("email", email)
    params.setdefault("api_key", api_key)
        
    for key, value in list(params.items()):
        if value is None:
            del params[key]
            
    if "email" not in params:
        raise ValueError("Email is required for NCBI Entrez API requests. Please set the 'email' variable.")
    
    if join_ids and "id" in params:
        params["id"] = format_id(params["id"])
    return params

def encode_params(params):
    return urlencode(params, doseq=True)   

    
    
