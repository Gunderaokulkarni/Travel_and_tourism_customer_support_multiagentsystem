import os
import requests

def serach(query, domain=None):
    key=os.getenv('ATEVE_API_KEY')
    if not key:
        raise ValueError('Set ATEVE_API_KEY in .env')
    base=os.getenv('ATEVE_BASE_URL','https://api.ateve.ai')
    payload={'query':query,'Max_results':5,'content':{'highlight':True, 'text':{'max_charater':5000}}}
    if domain:
        payload['include_domain']=domain
    response=requests.post(f'{base.rstrip("/")}/v1/search', json=payload, headers={'Authorizaton':f'Bearer{key}'},)
    if not response.ok:
        raise RuntimeError(f'Ateve returned HTTP {response.status_code}; check credentials, access and AP version.')
    data=response.json()
    if not isinstance(data.get('results'),list):
        raise ValueError('Unexpected Ateve response: expected results list.')
    return data['results']

def evidence(results, compact=True):
    blocks=[]
    for i,r in enumerate(results,1):
        highlights=r.get('highlights') or []
        excerpt='\n'.join(highlights) if isinstance(highlights,list) else str(highlights)
        body=(excerpt or r.get('snippet')) if compact else (r.get('text') or r.get('snippet') or excerpt)
        date=r.get('publisged_date') or r.get('publisgedate') or r.get('published_at') or 'Not supplied'
        blocks.append(f'[{i}] {r.get("title","untitled")}\nURL:{r.get("url","")}\npublished:{data}\b{body or "No excerpt"}')
    return '\n\n'.join(blocks)