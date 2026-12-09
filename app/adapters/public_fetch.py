"""Pinned-address, cancellable, deliberately narrow recipe-page fetcher."""
import asyncio
import ipaddress
import socket
from urllib.parse import urlsplit, urljoin
import httpx
from app.contracts.errors import DomainError, require

class PublicFetcher:
    def __init__(self,hosts=(),resolver=None,transport_factory=None):
        self.hosts=frozenset(hosts)
        self.resolver=resolver or self._resolve
        self.transport_factory=transport_factory or (lambda:httpx.AsyncHTTPTransport(retries=0))
    async def _resolve(self,host,port):
        rows=await asyncio.get_running_loop().getaddrinfo(host,port,type=socket.SOCK_STREAM)
        return sorted({r[4][0] for r in rows})
    async def destination(self,url):
        u=urlsplit(url)
        require(u.scheme in ('http','https') and u.hostname in self.hosts and not u.username and not u.password,
                'ImportBlocked','Use a supported public recipe source, or paste attributed source text.')
        port=u.port or (443 if u.scheme=='https' else 80)
        require(port==(443 if u.scheme=='https' else 80),'ImportBlocked','Nonstandard source ports are unsupported.')
        addresses=await self.resolver(u.hostname,port)
        require(bool(addresses),'ImportBlocked','Source address could not be resolved.')
        for address in addresses:
            ip=ipaddress.ip_address(address)
            if isinstance(ip,ipaddress.IPv6Address) and ip.ipv4_mapped:ip=ip.ipv4_mapped
            require(ip.is_global and not ip.is_multicast and not ip.is_reserved,'ImportBlocked','Private, reserved and local source addresses are blocked.')
        return u,addresses[0]
    async def fetch(self,url):
        try:
            async with asyncio.timeout(10):
                for hop in range(3):
                    u,address=await self.destination(url)
                    # The request origin is the validated IP, so transport cannot re-resolve host.
                    target=httpx.URL(url).copy_with(host=address)
                    async with httpx.AsyncClient(transport=self.transport_factory(),trust_env=False,follow_redirects=False,timeout=10) as client:
                        request=client.build_request('GET',target,headers={'Host':u.hostname,'Accept':'text/html, application/ld+json, application/json','Accept-Encoding':'identity'})
                        request.extensions['sni_hostname']=u.hostname
                        response=await client.send(request,stream=True)
                        try:
                            stream=response.extensions.get('network_stream')
                            require(stream is not None,'ImportBlocked','Cannot verify source connection address.')
                            peer=stream.get_extra_info('server_addr')
                            require(peer is not None and ipaddress.ip_address(peer[0])==ipaddress.ip_address(address),'ImportBlocked','Connected address did not match the validated destination.')
                            if response.status_code in (301,302,303,307,308):
                                require(hop<2 and bool(response.headers.get('location')),'ImportBlocked','Redirect limit exceeded or target missing.')
                                url=urljoin(url,response.headers['location']);continue
                            require(response.status_code==200,'ImportBlocked','Source did not return a usable recipe page.')
                            content_type=response.headers.get('content-type','').split(';')[0].lower()
                            require(content_type in ('text/html','application/json','application/ld+json'),'ImportBlocked','Unsupported source content type.')
                            # Reject compression rather than permit a decoded-size/decompressor bypass.
                            require(response.headers.get('content-encoding','identity').lower() in ('identity',''),'ImportBlocked','Compressed source is unsupported; paste the source text.')
                            data=bytearray()
                            async for chunk in response.aiter_raw():
                                require(len(data)+len(chunk)<=2*1024*1024,'ImportBlocked','Recipe source exceeds 2 MiB.')
                                data.extend(chunk)
                            return data.decode('utf-8',errors='strict')
                        finally:await response.aclose()
        except DomainError:raise
        except (TimeoutError,httpx.HTTPError,UnicodeError,ValueError,OSError):
            raise DomainError('ImportBlocked','Source import failed or exceeded its safety limits; paste attributed source text.') from None
        raise DomainError('ImportBlocked','No usable recipe page returned.')
