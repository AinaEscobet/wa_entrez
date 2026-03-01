from .utils import _construct_params, encode_params

class WAEntrezClient:
    
    BASE_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
    
    def __init__(self, open_url, email=None, tool="biopython", api_key=None):
        self.open_url = open_url
        self.email = email
        self.tool = tool
        self.api_key = api_key

    def _build_url(self, endpoint, params, post=None, join_ids=True):
    
        params = _construct_params(params, tool = self.tool, email = self.email, api_key = self.api_key, join_ids=join_ids)
        params_str = encode_params(params)
        
        if post is None and len(params_str) > 1000:
            # If params are too long for GET, return POST URL instead
            post = True
        if post is None and "id" in params:
            id_count = params["id"].count(",") + 1
            if id_count > 200:
                post = True
        if post:
            return endpoint, "POST", params_str.encode("utf-8")
        else:       
            return endpoint + "?" + params_str, "GET", None
        
    def _request(self, endpoint, params=None, post=None, join_ids=True):
        url, method, data = self._build_url(endpoint, params, post=post, join_ids=join_ids)
        return self.open_url(url, method=method, data=data)
    
    # Endpoints 
    def wa_efetch(self, db, **kwargs):
        endpoint = self.BASE_URL + "efetch.fcgi"
        params = {"db" : db}
        params.update(kwargs)
        return self._request(endpoint, params=params)

    def wa_esearch(self, db, term,  **kwargs):
        endpoint = self.BASE_URL + "esearch.fcgi"
        params = {"db": db, "term": term}
        params.update(kwargs)
        return self._request(endpoint, params=params)

    def wa_elink(self, **kwargs):
        endpoint = self.BASE_URL + "elink.fcgi"
        params = {}
        params.update(kwargs)
        return self._request(endpoint, params=params, join_ids=False)

    def wa_einfo(self, **kwargs):
        endpoint = self.BASE_URL + "einfo.fcgi"
        params = {}
        params.update(kwargs)
        return self._request(endpoint, params=params)

    def wa_esummary(self, **kwargs):
        endpoint = self.BASE_URL + "esummary.fcgi"
        params = {}
        params.update(kwargs)
        return self._request(endpoint, params=params)