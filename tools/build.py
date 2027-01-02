#!/usr/bin/env python3
"""Build the published site from src/index.html. Run from anywhere: python3 tools/build.py
Writes index.html, sw.js, version.json, robots.txt and sitemap.xml in the root of the repo. Do not edit those by hand.
The build adds the security policy, offline cache, install and search tags, and the version number."""
import hashlib, datetime
from pathlib import Path
R=Path(__file__).resolve().parent.parent
src=(R/'src/index.html').read_text(encoding='utf-8')
for js in ['pictures.js','sanskrit.js','sheets.js']:
    inc='<script src="'+js+'"></script>'; assert src.count(inc)==1
    src=src.replace(inc,'<script>\n'+(R/'src'/js).read_text(encoding='utf-8')+'</script>')
dev='<script src="../vendor/jspdf.umd.min.js"></script>'
local='<script src="vendor/jspdf.umd.min.js"></script>'
assert src.count(dev)==1
SITE='https://ws.kadali.uk/'
csp='''<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; connect-src 'self'; worker-src 'self'; object-src 'none'; base-uri 'none'">
<meta name="referrer" content="no-referrer">
'''
head='''<link rel="manifest" href="manifest.webmanifest">
<link rel="canonical" href="'''+SITE+'''">
<meta property="og:type" content="website">
<meta property="og:url" content="'''+SITE+'''">
<meta property="og:image" content="'''+SITE+'''icons/icon-512.png">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebApplication","name":"Worksheet Maker","url":"'''+SITE+'''","description":"Free printable maths and phonics worksheets for children aged 3 to 7, with answer keys, research-based levels and practice modes. Runs in the browser and works offline.","applicationCategory":"EducationalApplication","operatingSystem":"Any (web browser)","isAccessibleForFree":true,"inLanguage":"en","educationalLevel":"Early years and primary (ages 3 to 7)","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"}}</script>
<script>window.__offlineBuild=true;window.__build='__BUILD__';document.documentElement.classList.add('offline');</script>
'''
build=datetime.date.today().isoformat()+'.'+hashlib.sha256(src.encode()).hexdigest()[:6]
srv=src.replace(dev,csp+head.replace('__BUILD__',build)+local)

(R/'index.html').write_text(srv,encoding='utf-8')
extra=b''.join((R/f).read_bytes() for f in ['vendor/jspdf.umd.min.js','manifest.webmanifest','icons/icon-192.png','icons/icon-512.png','icons/icon-maskable-512.png'])
ver=hashlib.sha256(srv.encode()+extra).hexdigest()[:12]
(R/'sw.js').write_text((R/'tools/sw.template.js').read_text(encoding='utf-8').replace('__VERSION__',ver).replace('__BUILD__',build),encoding='utf-8')
(R/'version.json').write_text('{"build":"'+build+'"}\n',encoding='utf-8')
today=datetime.date.today().isoformat()
(R/'robots.txt').write_text('User-agent: *\nAllow: /\nDisallow: /src/\nDisallow: /tests/\nDisallow: /tools/\n\nSitemap: '+SITE+'sitemap.xml\n')
(R/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>'+SITE+'</loc><lastmod>'+today+'</lastmod></url>\n</urlset>\n')
print('built', build, 'cache', ver)
