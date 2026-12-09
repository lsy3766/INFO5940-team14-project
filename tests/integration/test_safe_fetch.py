import asyncio
import pytest,httpx
from app.adapters.public_fetch import PublicFetcher
from app.contracts.errors import DomainError

class Peer:
    def get_extra_info(self,name):return ('8.8.8.8',443)

async def public(host,port):return ['8.8.8.8']

def run(handler):
    fetch=PublicFetcher({'source.example'},public,lambda:httpx.MockTransport(handler))
    return asyncio.run(fetch.fetch('https://source.example/recipe'))

def response(code=200,headers=None,content=b'fine'):
    return httpx.Response(code,headers=headers or {'content-type':'text/html'},stream=httpx.ByteStream(content),extensions={'network_stream':Peer()})

def test_ip_pinning_and_host():
    def handle(request):
        assert request.url.host=='8.8.8.8' and request.headers['host']=='source.example'
        assert request.extensions['sni_hostname']=='source.example'
        return response()
    assert run(handle)=='fine'

@pytest.mark.parametrize('address',['127.0.0.1','10.0.0.1','::1','::ffff:127.0.0.1','169.254.169.254','224.0.0.1','ff0e::1'])
def test_private_resolution_rejected(address):
    async def resolver(host,port):return [address]
    fetch=PublicFetcher({'source.example'},resolver)
    with pytest.raises(DomainError):asyncio.run(fetch.fetch('https://source.example/'))

def test_redirect_private_and_hop_limit():
    with pytest.raises(DomainError):run(lambda r:response(302,{'location':'http://127.0.0.1/'}))
    calls=[]
    def loop(r):calls.append(1);return response(302,{'location':'/again'})
    with pytest.raises(DomainError):run(loop)
    assert len(calls)==3

@pytest.mark.parametrize('headers,body',[({'content-type':'text/html','content-encoding':'gzip'},b'abc'),({'content-type':'text/html'},b'x'*(2*1024*1024+1)),({'content-type':'application/octet-stream'},b'abc')])
def test_size_type_compression_rejected(headers,body):
    with pytest.raises(DomainError):run(lambda r:response(headers=headers,content=body))

from hypothesis import given,strategies as st
@given(st.ip_addresses())
def test_generated_address_guard_matches_public_unicast_rule(address):
    import ipaddress
    text=str(address)
    async def resolver(host,port):return [text]
    fetch=PublicFetcher({'source.example'},resolver)
    normalized=address.ipv4_mapped if isinstance(address,ipaddress.IPv6Address) and address.ipv4_mapped else address
    allowed=normalized.is_global and not normalized.is_multicast and not normalized.is_reserved
    try:asyncio.run(fetch.destination('https://source.example/'))
    except DomainError:assert not allowed
    else:assert allowed
