from html import escape
from pathlib import Path
from math import sin, cos, pi
import re
import shutil
import os
from interiors import PAGES
from photo_album import render_album
from contact_links import MAILTO, WIKIMEDIA_LINKS, render_contact_links

ROOT = Path(__file__).resolve().parent
DIST = ROOT / 'dist'
DIST.mkdir(exist_ok=True)
shutil.copytree(ROOT/'assets', DIST/'assets', dirs_exist_ok=True)

def ink(name, viewbox, body):
    (DIST/'assets'/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" fill="none">{body}</svg>',encoding='utf-8')

def wave(i):
    pts=[]
    for x in range(0,601,6):
        v=x/600
        y=65+28*cos(v*2*pi+i*.095)+17*sin(v*4*pi-i*.136)+(i-14)*(0.7+.9*sin(v*pi))
        pts.append(f'{x},{y:.1f}')
    return '<polyline points="'+' '.join(pts)+f'" stroke="#ddd" stroke-width=".65" opacity="{.24+.28*sin(i*pi/30):.2f}"/>'

ink('waves.svg','0 0 600 130',''.join(wave(i) for i in range(30)))
nodes=[(20,80),(83,37),(147,64),(209,28),(251,86),(313,55),(367,99),(440,44),(498,72),(569,25)]
ink('graph.svg','0 0 600 125',''.join(
    f'<path d="M{x} {y} Q {(x+x1)/2} {(y+y1)/2-24} {x1} {y1}" stroke="#ddd" stroke-width=".85" opacity=".42"/>'
    for i,(x,y) in enumerate(nodes) for x1,y1 in nodes[i+1:i+4]
)+''.join(f'<circle cx="{x}" cy="{y}" r="{4 if i % 3 else 8}" fill="#191919" stroke="#ddd" opacity=".95"/>'
          for i,(x,y) in enumerate(nodes)))
rim=''.join(f'<ellipse cx="80" cy="80" rx="{23+i*1.44}" ry="{10+i*2.2}" transform="rotate({i*8.5} 80 80)" stroke="#9f9f9f" stroke-width=".58" opacity=".43"/>'
            for i in range(25))
ink('monogram.svg','0 0 160 160','<rect width="160" height="160" rx="25" fill="#222"/>'
    +rim+'<circle cx="80" cy="80" r="30" fill="#171717" stroke="#999"/>'
    +'<text x="80" y="87" text-anchor="middle" fill="#f6f6f6" font-family="system-ui,sans-serif" font-weight="650" font-size="24">VG</text>')
ink('mark.svg','0 0 32 32','<path d="M16 2 29 10v12l-13 8L3 22V10z" stroke="#f2f2f2" stroke-width="1.8"/>'
    +'<path d="m9 11 7 11 7-11" stroke="#f2f2f2" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>')

PAGES['/'] = ('Home', '''
<div class="status-wrap"><a class="status" href="/visitors">Open to engineering internships</a></div>
<section class="grid hero" aria-label="Introduction and featured work">
 <article class="card bio">
  <div class="bio-main"><img class="monogram" src="/assets/monogram.svg" width="126" height="126" alt="">
   <div><span class="eyebrow">Software engineer</span><h1>Vedant Gharat</h1>
   <p>I build tools people can use and maintain, from React interfaces to deployment workflows. I study Information Technology at VESIT in Mumbai.</p></div></div>
  <div class="inset"><header><span class="mark" aria-hidden="true">OSS</span><div><h2 style="font-size:1rem;margin:0">Open-source work</h2><span class="eyebrow" style="margin:0">Wikimedia · Gerrit · GitHub</span></div></header>
   <p>Two WDAudioLex patches merged: a privacy page and a language filter for the contributions page.</p>
   <div class="badges"><a class="tag" href="https://gerrit.wikimedia.org/r/dashboard/iyiyk-vedant">Gerrit reviews</a><a class="tag" href="/about">Engineering background</a></div></div>
 </article>
 <div class="hero-right">
  <a href="/works/nivasa" class="card spot linkcard"><div class="spot-head"><span class="mark spot-nivasa-logo" aria-hidden="true">NV</span><div><h2>NIVASA</h2><p>Real estate tokenization on Hedera</p></div></div>
   <div class="spot-coords"><span>Document</span><span>Analyze</span><span>Verify</span></div><p class="spot-label">Project spotlight · ETHGlobal Mumbai</p></a>
  <div class="duo"><a href="/about" class="card linkcard"><span class="cardstamp" aria-hidden="true">My Story</span><span class="eyebrow">Background</span><h2>About me</h2></a>
  <a href="/works" class="card linkcard"><span class="cardstamp" aria-hidden="true">My Work</span><span class="eyebrow">Selected projects</span><h2>What I’ve built</h2></a></div>
 </div>
</section>
<nav class="social" aria-label="Project and contributor links">
 <a class="pill" href="https://github.com/iykyk-vedant">GitHub</a>
 <a class="pill" href="https://gerrit.wikimedia.org/r/dashboard/iyiyk-vedant">Wikimedia Gerrit</a>
 <a class="pill" href="https://ethglobal.com/showcase/nivasa-byhq9">ETHGlobal</a>
 <a class="pill" href="/works/atomicbridge">AtomicBridge</a>
 <a class="pill" href="/contact">Get in touch</a>
</nav>
<section class="grid" aria-label="Explore the portfolio">
 <a href="/service" class="card linkcard feature service"><span class="eyebrow">Frontend · APIs · Deployment</span><h2>What I can help with</h2></a>
 <a href="/articles" class="card linkcard feature writing"><span class="eyebrow">Engineering notes</span><h2>Notes from building</h2></a>
</section>
<section class="grid more" aria-label="More">
 <a href="/collection" class="card linkcard"><span class="eyebrow">Bookmarks</span><h2>Things worth exploring</h2></a>
 <a href="/contact" class="card linkcard"><span class="eyebrow">Internships · Open source</span><h2>Let’s talk</h2></a>
</section>
''')


def case_art(kind='waves'):
    return f'<div class="case-art" aria-hidden="true"><img src="/assets/{kind}.svg" alt=""></div>'

def filters(labels):
    return '<div class="filters" role="group" aria-label="Filter cards">' + ''.join(
        f'<button class="pill" type="button" data-filter="{escape(label)}" aria-pressed="{str(i==0).lower()}">{escape(label)}</button>'
        for i,label in enumerate(labels)) + '</div>'

def add_filters(route, labels, groups):
    title, body=PAGES[route]
    body=body.replace('<section class="grid"',filters(labels)+'<section class="grid filtered"',1)
    iterator=iter(groups)
    body=re.sub(r'<article class="card">',lambda _: f'<article class="card" data-group="{next(iterator)}">',body)
    PAGES[route]=(title,body)

add_filters('/works',['All','Verification','Distributed systems','Cloud engineering','Open source'],['Verification','Distributed systems','Cloud engineering','Open source'])
add_filters('/collection',['All','Platforms','Documentation'],['Platforms','Documentation','Documentation','Platforms'])

title,body=PAGES['/about']
body=body.replace('<section class="pagehead">','<section class="pagehead abouthead"><img class="about-image" width="220" height="220" src="/assets/monogram.svg" alt="">',1)
body=body.replace('<p class="eyebrow">','<div><p class="eyebrow">',1).replace('</section>','</div></section>',1)
PAGES['/about']=(title,body.replace('<section class="grid"', '<section class="badges skillstrip" aria-label="Technical toolkit"><span class="tag">TypeScript</span><span class="tag">React</span><span class="tag">Next.js</span><span class="tag">Go</span><span class="tag">PostgreSQL</span><span class="tag">Docker</span><span class="tag">GitHub Actions</span></section><section class="grid"',1))

title,body=PAGES['/service']
body=body.replace('<section class="pagehead">','<div class="service-strip"><span>Build</span><span>Test</span><span>Deploy</span></div><section class="pagehead">',1)
body=body.replace('<section class="grid" aria-label="Page details">','<div class="service-layout"><aside class="card service-index" aria-label="Services"><a href="#frontend">Frontend</a><a href="#backend">Backend</a><a href="#reliability">Reliability</a><a href="#open-source">Open source</a></aside><section class="grid" aria-label="Page details">',1)
ids=iter(['frontend','backend','reliability','open-source'])
PAGES['/service']=(title,re.sub(r'<article class="card">',lambda _:f'<article class="card" id="{next(ids)}">',body)+'</div>')

title,body=PAGES['/contact']
body=body.replace('</section>',f'<div class="contact-actions"><button class="pill" type="button" data-copy-email>Copy email</button><a class="pill" href="{MAILTO}">Send a message</a><span role="status" data-copy-status></span></div></section>',1)
PAGES['/contact']=(title,body)
title,body=PAGES['/visitors']
body=body.replace('</section>','</section><form class="card guestbook" data-guestbook><h2>Leave a note</h2><p>This is a preview guestbook. Notes stay in this browser and are not sent to Vedant.</p><label for="visit-note">Your note</label><input id="visit-note" maxlength="140" required><button type="submit" class="pill">Save note</button><ul aria-live="polite"></ul></form>',1)
PAGES['/visitors']=(title,body)

ARTICLES=[
 ('repair-workflow','Making repair tag entry faster',
  ['The repair workflow had to keep working while the paper process moved to software. We built separate screens for tag entry, parts consumption and dispatch so each person could see the next step without navigating a shared spreadsheet.',
   'Tag entry went from 160 seconds to 40 seconds. The useful lesson was to measure the everyday step that staff kept repeating, rather than counting the number of features we shipped.']),
 ('wikimedia-review','Two focused Wikimedia patches',
  ['WDAudioLex needed a privacy page and a language filter. I submitted those as separate Gerrit changes so reviewers could look at one decision at a time.',
   'Working in an existing codebase taught me to make the smallest change that solves the problem and be specific about what I tested. Both patches were merged.']),
 ('atomic-settlement','When do both sides of a payment settle?',
  ['AtomicBridge was a team prototype for settling a payment across Indian rupees and Singapore dollars. The design tried to avoid a situation where one leg of the payment went through without the other.',
   'Hyperledger Fabric gave us two distinct tools: endorsement policies for deciding who can approve a transaction, and private data collections for controlling who can read its sensitive details. Keeping those concerns separate helped us reason about what each participant could do.']),
]
for slug,title,paragraphs in ARTICLES:
    path='/articles/'+slug
    PAGES[path]=(title,'<article class="reading"><p class="eyebrow"><a href="/articles">Articles</a> / Engineering notes</p><h1>'+escape(title)+'</h1><p class="byline">Vedant Gharat</p>'+case_art()+''.join('<p>'+escape(p)+'</p>' for p in paragraphs)+'</article>')
title,body=PAGES['/articles']
def editorial(match):
    idx,title0,p0 = next(article_items)
    return match[0].replace('<article class="card">','<article class="card editorial">'+case_art('graph' if idx==1 else 'waves'),1).replace('</article>',f'<a class="pill" href="/articles/{title0}">Read note</a></article>')
article_items=iter((i,x[0],x[1]) for i,x in enumerate(ARTICLES))
PAGES['/articles']=(title,re.sub(r'<article class="card">.*?</article>',editorial,body))
for route in ['/works/nivasa','/works/atomicbridge']:
    title,body=PAGES[route]
    PAGES[route]=(title,'<div class="reading case"><p class="eyebrow"><a href="/works">Works</a> / Case study</p>'+body.replace('</section>','</section>'+case_art('graph'),1)+'</div>')

from home_fidelity import HOME
from catalog_fidelity import PAGES as CATALOG_PAGES
from profile_fidelity import PAGES as PROFILE_PAGES
PAGES.update(CATALOG_PAGES)
PAGES.update(PROFILE_PAGES)
PAGES["/"] = HOME

NAV=[('/', 'Home'),('/about','About'),('/works','Works'),('/service','Services'),('/articles','Articles'),
     ('/collection','Collection'),('/contact','Contact')]
def render(route,title,body):
    active='/works' if route.startswith('/works/') else route
    nav=''.join(f'<li><a href="{href}"'+(' aria-current="page"' if href==active else '')+f'>{label}</a></li>'
                for href,label in NAV)
    footer=''.join(f'<a href="{href}">{label}</a>' for href,label in NAV[1:]+[('/sponsor','Sponsor'),('/visitors','Visitors'),('/rss.xml','RSS Feed'),('/sitemap.xml','Sitemap')])
    title='Vedant Gharat | Software Portfolio' if route=='/' else f'{title} | Vedant Gharat'
    has_album=route in ('/', '/about')
    album_assets='<link rel="stylesheet" href="/assets/photo-album.css?v=3"><script src="/assets/photo-album.js?v=2" defer></script>' if has_album else ''
    album=render_album() if has_album else ''
    meeting_assets = '<link rel="stylesheet" href="/assets/meeting-picker.css?v=1"><script src="/assets/meeting-picker.js?v=1" defer></script>' if route == '/contact' else ''
    showcase_version = {'/': 2, '/works/nivasa': 4, '/works/amaze-on-work': 5, '/works/vyapare': 7, '/works/atomicbridge': 8, '/works/corridorflow': 9, '/works/astitva': 10}.get(route)
    project_css = f'<link rel="stylesheet" href="/assets/nivasa-brand.css?v={showcase_version}">' if showcase_version else ''

    body=re.sub(r'\s*<span aria-hidden="true">↗</span>', '', body)
    body=re.sub(r'(<(?:p|span) class="eyebrow">)\d{2} / ',r'\1',body)
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="Vedant Gharat’s software projects, engineering notes, and open-source work.">
<link rel="icon" href="/assets/mark.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/site.css"><link rel="stylesheet" href="/assets/motion.css?v=5"><link rel="stylesheet" href="/assets/home-fidelity.css?v={9 if route=='/' else 6}"><script src="/assets/site.js" defer></script><script src="/assets/motion.js?v={8 if route=='/' else 6}" defer></script><script src="/assets/home-fidelity.js?v=5" defer></script>
<link rel="stylesheet" href="/assets/catalog-fidelity.css?v=5"><link rel="stylesheet" href="/assets/profile-fidelity.css?v={10 if route=='/about' else 5}">
<script src="/assets/catalog-fidelity.js?v=5" defer></script><script src="/assets/profile-fidelity.js?v={6 if route=='/contact' else 5}" defer></script>{album_assets}{project_css}{meeting_assets}{'<script src="/assets/github-activity.js" defer></script>' if route=='/about' else ''}</head>
<body><a class="skip" href="#content">Skip to content</a>
<header class="topbar shell"><a class="brand" href="/" aria-label="Vedant Gharat home"><img src="/assets/mark.svg" width="28" height="28" alt=""></a>
<button class="nav-toggle pill" aria-expanded="false" aria-controls="primary-nav" type="button">Menu</button>
<ul class="nav" id="primary-nav" aria-label="Primary navigation">{nav}</ul>
<a class="pill" href="/sponsor">Sponsor</a></header>
<main id="content" class="shell {'homepage' if route=='/' else 'page-content'}">{body}{album}</main>
<footer class="footer shell"><div class="footer-top"><div class="footer-bio"><a class="brand" href="/" aria-label="Vedant Gharat home"><img src="/assets/mark.svg" width="28" height="28" alt=""></a><a class="pill social-main" href="/contact"><span class="social-avatar" aria-hidden="true">VG</span><span><strong>Vedant Gharat</strong><small>Software engineer</small></span><span class="tag">Connect</span></a></div><div class="footer-links"><nav aria-label="Explore"><span class="eyebrow">Explore</span>{footer}</nav><nav aria-label="Elsewhere"><span class="eyebrow">Elsewhere</span>{render_contact_links(icons=True)}{render_contact_links(WIKIMEDIA_LINKS, icons=True)}<a href="https://ethglobal.com/showcase/nivasa-byhq9">ETHGlobal</a><a href="{MAILTO}">Email</a></nav></div></div><div class="footer-base"><p>© Vedant Gharat · Mumbai, India</p><a href="#content" class="tag">Back to top</a></div></footer>
</body></html>'''

for route,(title,markup) in PAGES.items():
    loc=DIST/route.lstrip('/')/'index.html'
    loc.parent.mkdir(parents=True,exist_ok=True)
    loc.write_text(render(route,title,markup),encoding='utf-8')
(DIST/'404.html').write_text(render('/404','Not found','<section class="pagehead"><h1>Page not found</h1><p>This page may have moved.</p><a class="pill" href="/">Back to home</a></section>'),encoding='utf-8')

# Feed and map are generated from the current original content, not the reference site.
origin=os.environ.get('PORTFOLIO_ORIGIN','https://vedant-portfolio-preview.honeyjam262146.chatgpt.site').rstrip('/')
def public_url(route):
    return escape(origin + route.rstrip('/') + '/', quote=True)
articles=[(route,title) for route,(title,_) in sorted(PAGES.items()) if route.startswith('/articles/')]
feed=''.join(f'<item><title>{escape(title)}</title><link>{public_url(route)}</link><guid>{public_url(route)}</guid></item>' for route,title in articles)
(DIST/'rss.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Vedant Gharat: Engineering Notes</title><link>'+public_url('/articles')+'</link><description>Original engineering notes and labeled preview entries.</description>'+feed+'</channel></rss>',encoding='utf-8')
(DIST/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{public_url(route)}</loc></url>' for route in sorted(PAGES))+'</urlset>',encoding='utf-8')
(DIST/'robots.txt').write_text('User-agent: *\nDisallow: /\n',encoding='utf-8')
