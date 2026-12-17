"""Run from the repository root with Python 3.9+ after building."""
from specialties import SPECIALTIES
import json, re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from urllib.robotparser import RobotFileParser
from xml.etree import ElementTree

base = 'https://www.utsservice.ca/'
urls = [n.text for n in ElementTree.parse('sitemap.xml').iterfind('.//{*}loc')]
assert len(urls) == len(set(urls))
assert set(urls) == {base + str(p)[:-10] for p in Path('.').rglob('index.html')}
robots = RobotFileParser()
robots.parse(Path('robots.txt').read_text().splitlines())
titles, descriptions, links, ids = set(), set(), [], {}

class Document(HTMLParser):
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            ids[url].add(a['id'])
        if tag == 'meta' and a.get('name') == 'description':
            assert a['content'] and a['content'] not in descriptions, url
            descriptions.add(a['content'])
        for key in ('href','src','srcset'):
            if a.get(key):
                for part in (a[key].split(',') if key == 'srcset' else [a[key]]):
                    target = urljoin(url, part.split()[0])
                    if target.startswith(base):
                        links.append((url,urlsplit(target)))

for url in urls:
    ids[url] = set()
    for agent in 'Googlebot Bingbot Google-Extended OAI-SearchBot ChatGPT-User Claude-SearchBot PerplexityBot'.split():
        assert robots.can_fetch(agent, url)
    body = Path(url[len(base):]+'index.html').read_text()
    Document().feed(body)
    assert body.count("G-FBTDJ3ZKVH") == body.count("googletagmanager.com/gtag/js") == 1, url
    assert "gtm.js?id=" not in body and "send_page_view: false" in body, url
    assert re.findall('<link rel="canonical" href="(.*?)"',body) == [url], url
    headings = [int(level) for level in re.findall(r'<h([1-6])\b', body)]
    assert 'noindex' not in body and headings.count(1) == 1 and headings[0] == 1, url
    assert all(b <= a + 1 for a, b in zip(headings, headings[1:])), (url, headings)
    title, = re.findall('<title>(.*?)</title>',body)
    assert title and title not in titles, url
    titles.add(title)
    graph = json.loads(re.search('<script type="application/ld\\+json">(.*?)</script>',body)[1])['@graph']
    types = {item['@type'] for item in graph}
    assert {'WebSite','LocalBusiness'} <= types and sum(t.endswith('Page') for t in types) == 1, url
    if url != base:
        assert 'BreadcrumbList' in types
    if re.search('/(services|service-areas)/[^/]+/$',url):
        assert 'Service' in types
    if re.search('/knowledge-centre/[^/]+/$',url):
        assert 'TechArticle' in types
# Specialist pages reuse their parent form choice unless they have a dedicated option.
assert len({d['path'] for d in SPECIALTIES}) == 6
for d in SPECIALTIES:
    path = d['path']
    assert base+path in urls
    page = Path(path,'index.html').read_text()
    assert 'contact/?service='+d.get('request', d['parent'])+'#request' in page
    graph = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',page)[1])['@graph']
    service, = [n for n in graph if n['@type']=='Service']
    assert service['url'] == base+path
    for source in ['services/', 'services/'+d['parent']+'/']:
        assert any(src==base+source and dest.path=='/'+path for src,dest in links), path
    for ref in ['llms.txt','llms-full.txt']:
        assert base+path in Path(ref).read_text()
# Each service must be discoverable without JavaScript and selectable on both forms.
services = {u[len(base+'services/'):].strip('/') for u in urls
            if u.startswith(base+'services/') and u[len(base):].count('/') == 2}
for path in ['index.html', 'services/index.html', 'contact/index.html']:
    html = Path(path).read_text()
    content = html.split('<main ',1)[1].split('</main>')[0]
    if path != 'contact/index.html':
        for key in services:
            assert 'services/'+key+'/' in content, (path, key)
    if path != 'services/index.html':
        assert 'aria-describedby="request-help"' in content and 'id="request-help"' in content
        assert 'data-service="intercom" value="Intercom or buzzer"' in content
        assert sorted(re.findall('data-service="([^"]+)"',content)) == sorted(services | {"intercom"})
    nodes = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',html)[1])['@graph']
    catalog = next(n['hasOfferCatalog'] for n in nodes if n['@type']=='LocalBusiness')
    assert {i['itemOffered']['url'] for i in catalog['itemListElement']} == {
        base+'services/'+key+'/' for key in services}
assert 'universal-washroom-automation' in services
assert 'contact/?service=intercom#request' in Path('services/access-control/index.html').read_text()
for key in services:
    page = Path('services',key,'index.html').read_text()
    assert 'contact/?service='+key+'#request' in page
    for reference in ['llms.txt','llms-full.txt']:
        assert base+'services/'+key+'/' in Path(reference).read_text()
assert len(descriptions) == len(urls)
for source,t in links:
    dest = base+t.path[1:]
    assert dest in ids or Path(t.path[1:]).is_file(), (source,dest)
    if t.fragment and dest in ids:
        assert t.fragment in ids[dest], (source,t)
assert 'noindex' in Path('404.html').read_text()
for filename in ['llms.txt','llms-full.txt']:
    for link in re.findall(r'\]\((https://www\.utsservice\.ca/[^)]+)\)', Path(filename).read_text()):
        assert link.split('#')[0] in urls + [base+'llms-full.txt'], link
print(len(urls), 'pages and', len(links), 'internal references passed')
