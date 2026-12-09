from fastapi.testclient import TestClient
from app.bootstrap import build
from app.config import Config
from app.api import create_app

def test_api_local_validation_and_no_key_leak(tmp_path):
    services=build(Config(db_path=str(tmp_path/'api.sqlite3'),api_key='sentinel-never-expose'))
    with TestClient(create_app(services)) as client:
        assert client.get('/health').status_code==200
        assert client.get('/recipes/coverage').json()['eligible_distinct']==0
        assert client.put('/preferences',json={'revision':0,'diners':0}).status_code==422
        assert client.put('/preferences',json={'revision':0,'diners':2}).status_code==200
        assert client.get('/preferences').json()['diners']==2
        assert client.get('/inventory',headers={'origin':'https://evil.example'}).status_code==403
        response=client.post('/cooking-confirmations',json={'confirmed':True})
        assert response.status_code==422 and 'sentinel' not in response.text
        assert client.get('/inventory').json()['version']==0

def test_import_preview_cancel_then_explicit_reviewed_save(tmp_path,recipe):
    import asyncio,httpx
    from app.adapters.public_fetch import PublicFetcher
    class Peer:
        def get_extra_info(self,name):return ('8.8.8.8',443)
    async def resolver(host,port):return ['8.8.8.8']
    payload=b'<script type="application/ld+json">{"@type":"Recipe","name":"Fictional rice fixture","recipeIngredient":["100 g raw rice"]}</script>'
    def handle(request):return httpx.Response(200,headers={'content-type':'text/html'},stream=httpx.ByteStream(payload),extensions={'network_stream':Peer()})
    s=build(Config(db_path=str(tmp_path/'import.sqlite3'),api_key=''))
    s.recipes.fetcher=PublicFetcher({'source.example'},resolver,lambda:httpx.MockTransport(handle))
    with TestClient(create_app(s)) as client:
        preview=client.post('/recipe-import-previews',json={'source':'https://source.example/recipe'})
        assert preview.status_code==200 and preview.json()['review_required']
        assert client.get('/recipes').json()==[] and client.get('/inventory').json()['version']==0
        body=recipe.model_dump(mode='json')
        response=client.post('/recipes',json={'recipe':body,'expected':0,'confirmed':True})
        assert response.status_code==200 and len(client.get('/recipes').json())==1
        assert client.get('/inventory').json()['version']==0
        rejected=client.post('/cooking-confirmations',json={'preview_id':'not-a-preview','request_id':'no-consent','action':'cook','confirmed':False})
        assert rejected.status_code==422 and client.get('/cooking-events').json()==[]
