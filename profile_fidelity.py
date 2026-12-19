"""Original, offline-friendly content and layouts for five portfolio routes."""
from html import escape
from photo_album import avatar_link
from meeting_picker import meeting_picker
from math import sin, cos, pi
from contact_links import EMAIL, GERRIT, MAILTO, SOCIAL_LINKS, WIKIMEDIA_LINKS, render_contact_links

E = escape
GH = 'https://github.com/iykyk-vedant'
RV = 'data-fidelity-reveal'
def panel(tag, cls, body): return f'<{tag} class="pf-panel {cls}" {RV}>{body}</{tag}>'
def mark(): return '<i class="pf-star" aria-hidden="true">✧</i>'
def chips(items): return ''.join('<span>'+E(x)+'</span>' for x in items)
def ctas(last='/works',lastlabel='Project shelf'):
    return '<div class="pf-ctas">'+''.join(f'<a href="{href}" class="pf-cta pf-cta-{i}" {RV}><i aria-hidden="true">{icon}</i><span>{label}</span><strong>{title}</strong><b aria-hidden="true">↗</b></a>' for i,(href,icon,label,title) in enumerate([(GH,'⌘','Elsewhere','My profile'),('/contact','✧','Have an idea?','Let’s build together.'),(last,'▤','Explore',lastlabel)]))+'</div>'

SKILLS={
    'Languages':['Java','JavaScript','TypeScript','SQL','Solidity','Go','Python'],
    'Frontend':['React','Next.js','Vite','Tailwind CSS','Context API','IndexedDB'],
    'Backend':['Spring Boot','Node.js','Express','REST APIs','WebSockets','Firebase Auth (Admin SDK)'],
    'Data & cache':['PostgreSQL (Neon)','MySQL','Redis (Upstash)','Flyway','Schema design'],
    'Blockchain':['Hedera ATS','Hyperledger Fabric','Hardhat','OpenZeppelin','Ethers.js','IPFS (Pinata)'],
    'Cloud / DevOps':['AWS','Docker','Nginx','Vercel','Render','mkcert','Linux'],
    'AI tooling':['0G AI','Amazon Bedrock AgentCore','Strands Agents SDK','OCR'],
    'Open source':['Git','GitHub','Gerrit','Phabricator','Code review','Documentation'],
    'Delivery':['Jenkins','GitHub Actions','Selenium','CI/CD','Unit testing','HTTPS'],
}
def skills():
    rows=[]
    for i,(name,opts) in enumerate(SKILLS.items()):
        group=chips(opts*2)
        rows.append(f'<div class="pf-skillrow"><b>{name}</b><div class="pf-mask"><div class="pf-track" style="--offset:-{i*3}s"><span>{group}</span><span aria-hidden="true">{group}</span></div></div></div>')
    return panel('section','pf-skills','<h2>Tools &amp; technologies</h2>'+''.join(rows))
def timeline(title, rows, *, heading_id=None, extra=""):
    s=''
    for icon,headline,sub,when,body in rows:
        s+=f'<details><summary><b class="pf-emblem">{icon}</b><span><strong>{headline}</strong><small>{sub}</small></span><i>{when}</i><b class="pf-chevron" aria-hidden="true">⌄</b></summary><div class="pf-detail"><p>{body}</p></div></details>'
    anchor=f' id="{heading_id}"' if heading_id else ''
    return panel('section','pf-stack pf-timeline',f'<h2{anchor}>{title}</h2>'+s+extra)
def about():
    portrait=avatar_link(320, 'pf-portrait-inner')
    bio=mark()+'''<h1>Vedant Gharat</h1><p class="pf-role">B.Tech IT <span>VESIT · Mumbai</span></p>
    <p>I’m a third-year student and full-stack developer. I like working on the bugs that only show up when people actually use a system.</p>
    <p>At Electrolyte Solutions, two operators could enter the same serial number at once. I fixed that race condition with WebSocket synchronization. In OpenAttend, I tackled a different kind of duplicate: a submission retried after a connection drops.</p>'''
    # Official event marks: ETHGlobal Mumbai event page; VESIT Syrus 7.0 flyer;
    # Elite Forums event artwork on Internshala; Smart India Hackathon official site.
    milestones=[
        ('2nd','Hedera bounty · ETHGlobal Mumbai 2026','ethglobal-mumbai'),
        ('1st','Winning team · Syrus 7.0','syrus-7'),
        ('1×','InnovaHack Chapter 1 · National-level finalist','innovahack'),
        ('2×','Smart India Hackathon internal round qualifier','sih'),
    ]
    posts={
        'ethglobal-mumbai': ('ETHGlobal Mumbai', 'https://www.linkedin.com/posts/vedant-gharat-b80390258_ethglobal-ethglobalmumbai-hedera-ugcPost-7530704258317361152-3sgo/'),
        'syrus-7': ('Syrus 7.0', 'https://www.linkedin.com/posts/prasadmahajan3000_we-won-syrus-70-organized-by-codecell-tinkerers-ugcPost-7525179984492044288-c5U8/'),
        'innovahack': ('InnovaHack Chapter 1', 'https://www.linkedin.com/posts/prasadmahajan3000_my-team-and-i-reached-the-finals-of-innovahack-ugcPost-7492416185901367297-zvwv/'),
    }
    cards=[]
    for rank,label,logo in milestones:
        post=''
        if logo in posts:
            event,url=posts[logo]
            post=f'<a class="pf-mark-post" href="{url}" aria-label="View LinkedIn post about {event}">View post <span aria-hidden="true">↗</span></a>'
        cards.append(
            f'<p><span class="pf-event-logo pf-event-{logo}"><img src="/assets/hackathon-{logo}.png" alt="" decoding="async"></span>'
            f'<span class="pf-mark-copy"><b>{rank}</b><span>{label}</span>{post}</span></p>'
        )
    stack=panel('section','pf-stack pf-milestones','<h2 id="hackathon-highlights">Hackathon highlights</h2><div class="pf-marks">'+''.join(cards)+'</div>')
    college_logo='<img class="pf-education-logo" src="/assets/vesit-education.png" alt="" width="220" height="325" decoding="async">'
    # Marks from the company LinkedIn page, Wikimedia Commons, Vercel Geist, and AWS on Credly.
    def org_logo(name, asset):
        return f'<img class="pf-org-logo pf-org-{name}" src="/assets/{asset}" alt="" decoding="async">'
    exp=timeline('Experience &amp; leadership',[
        (org_logo('electrolyte','about-electrolyte.jpg'),'Electrolyte Solutions','Full-stack developer intern · Navi Mumbai','Oct 2025 – Apr 2026',
         'I built the tag entry, parts consumption and dispatch workflow for a shop-floor team handling 300+ entries a day. Tag entry fell from 160 to 40 seconds. I led code reviews and resolved merge conflicts for our three-person team, then deployed the app on the internal network with Nginx and HTTPS. <a href="/works/electrolyte-repair-tracker">View the repair tracker ↗</a> · <a href="https://www.linkedin.com/in/vedant-gharat-b80390258/">LinkedIn profile ↗</a>'),
        (org_logo('wikimedia','about-wikimedia.svg'),'Wikimedia','Open-source contributor','Gerrit',
         'I contributed two merged patches to WDAudioLex: a privacy page and a language filter for the contributions page. <a href="/works/wdaudiolex">View the changes ↗</a>'),
        (org_logo('vercel','about-vercel.svg'),'Vercel CLI','Open-source contributor','PR #15837',
         'I traced a Go build failure to vendored dependencies. My proposed fix helped shape the maintainers’ final patch for issue #12350. <a href="/works/vercel-cli-investigation">Read the case study ↗</a>'),
        (college_logo,'VESIT','Class representative','2 years',
         'I represented my class for two consecutive years, coordinated with faculty and helped organize a hands-on technology event for first-year students. I also led teams on several academic projects.'),
    ], heading_id='experience-leadership')
    # Official college logo from the VESIT CodeCell site: /VESIT.png.
    cert_url='https://www.linkedin.com/in/vedant-gharat-b80390258/overlay/Certifications/1020361551/treasury/?profileId=ACoAAD9qg5ABU3r2Lw7Hw5Fgf9dCIhmvN4E9i-4'
    edu=timeline('Education &amp; training',[
        (college_logo,'B.Tech in Information Technology','VESIT, Mumbai · CGPA: 8.82','Third year',
         'Vivekanand Education Society Institute of Technology, Mumbai. My coursework and projects focus on data structures, object-oriented programming, concurrency and database design.'),
        (org_logo('aws','about-cloudquest.png'),'AWS Cloud Quest: Cloud Practitioner','AWS Training &amp; Certification','June 2026',
         'I completed AWS Cloud Quest: Cloud Practitioner in June 2026.'),
    ], heading_id='education-training',
       extra=f'<div class="pf-education-proof"><a href="{cert_url}" aria-label="View AWS Cloud Quest certificate on LinkedIn">View certificate <span aria-hidden="true">↗</span></a></div>')
    cal=panel('section','pf-stack pf-activity',
        '<h2 id="contribution-activity">Contribution activity</h2>'
        '<div data-github-activity><p><span data-github-status role="status">Loading GitHub activity…</span> · '
        '<a href="'+GH+'">View GitHub profile ↗</a></p>'
        '<div class="pf-github-chart" data-github-chart hidden>'
        '<div class="pf-github-scroll" tabindex="0" aria-label="Scroll GitHub calendar">'
        '<div class="pf-github-months" data-github-months aria-hidden="true"></div>'
        '<div class="pf-calendar" data-github-grid role="img" aria-label="GitHub contribution calendar"></div>'
        '</div><p class="pf-github-legend">Less <i style="--v:0"></i><i style="--v:1"></i><i style="--v:2"></i><i style="--v:3"></i><i style="--v:4"></i> More</p>'
        '</div><noscript><p>Enable JavaScript to show live activity, or open the GitHub profile.</p></noscript></div>')
    career='<div class="pf-background">'+exp+edu+'<p class="pf-brand-note">Vercel, the Vercel design, Next.js and related marks, designs and logos are trademarks or registered trademarks of Vercel, Inc. or its affiliates in the US and other countries.</p></div>'
    return '<div class="pf pf-about"><div class="pf-bio-grid">'+panel('div','pf-portrait',portrait)+panel('section','pf-bio',bio)+'</div>'+skills()+stack+career+cal+ctas()+'</div>'
SERV=[
    ('✦','AI workflows','Collect incident context and test proposed fixes in isolated containers.','Amazon Bedrock,Strands SDK,AgentCore,Docker','Amaze on Work','amaze-on-work'),
    ('⌘','Product engineering','Build role-based APIs and keep database changes reproducible with migrations.','Java,Spring Boot,React,PostgreSQL,Flyway,Docker','OpenAttend','openattend'),
    ('◈','Interface design','Keep attendance submissions in a local queue when a connection drops, then sync them on reconnect.','React,IndexedDB,Offline sync,REST APIs','OpenAttend','openattend'),
    ('☁','Cloud & infrastructure','Deploy an internal web application behind an Nginx reverse proxy with HTTPS.','Nginx,HTTPS,LAN,Node.js','Electrolyte Repair Tracker','electrolyte-repair-tracker'),
    ('▦','Data & architecture','Prevent duplicate attendance entries when a client retries the same request.','PostgreSQL,SHA-256,Idempotency,Spring Boot','OpenAttend','openattend'),
    ('◇','Open-source collaboration','Keep patches focused so reviewers can verify one change at a time.','Git,Gerrit,Phabricator,Code review','WDAudioLex','wdaudiolex'),
    ('↗','Workflow improvements','Catch mismatches between parts used and the bill of materials before dispatch.','PostgreSQL,Express,WebSockets,Validation','Electrolyte Repair Tracker','electrolyte-repair-tracker'),
    ('⬡','Web3 engineering','Link property documents to gated asset issuance and investor records.','Hedera,Asset Tokenization Studio,0G AI','NIVASA','nivasa'),
]
def service():
    stats=panel('section','pf-stats',''.join(f'<div><strong>{v}</strong><span>{l}</span></div>' for v,l in [('75%','Less tag entry time'),('02','Wikimedia patches'),('08','Areas to explore')]))
    nav=''.join(f'<button type="button" data-pf-service="{i}" aria-pressed="{str(i==0).lower()}" aria-controls="pf-service-panel"><i>{v[0]}</i>{v[1]}</button>' for i,v in enumerate(SERV))
    panes=''
    for i,(_,name,desc,tags,context,route) in enumerate(SERV):
        hidden='' if i==0 else ' hidden'
        panes+=f'<div class="pf-service-pane" data-pf-pane="{i}"{hidden}><h2>{name}</h2><p>{desc}</p><div class="pf-tags">{chips(tags.split(","))}</div><div class="pf-operated"><small>Field notes</small><strong>{context}</strong><a href="/works/{route}">View case study ↗</a></div></div>'
    return '<div class="pf pf-service">'+stats+'<div class="pf-service-grid">'+panel('div','pf-service-nav',nav)+'<section class="pf-service-right"><h1 '+RV+'><i>✷</i> My practice <i>✷</i></h1><div id="pf-service-panel" class="pf-panel pf-offering" '+RV+'>'+panes+'</div></section></div>'+ctas('/about','My background')+'</div>'
def contact():
    return f'''<div class="pf pf-contact"><div class="pf-contact-intro" {RV}><div class="pf-social"><a href="{GH}" class="pf-follow"><i>VG</i><span><strong>Vedant Gharat ✦</strong><small>@iykyk-vedant</small></span><b>GitHub ↗</b></a><a class="pf-mini" href="{GERRIT}" aria-label="Wikimedia Gerrit contributions">W</a></div><nav class="contact-social" aria-label="Social profiles">{render_contact_links(SOCIAL_LINKS + WIKIMEDIA_LINKS, css_class="social-icon-pill", icons=True)}</nav><button class="pf-copy" type="button" data-pf-copy="{EMAIL}" aria-label="Copy email address">▣ &nbsp; {EMAIL} &nbsp; ↗</button><p><a class="pill" href="{MAILTO}">Send an email</a></p><div class="pf-switch"><button type="button" data-pf-tab="message" aria-controls="contact-message" aria-pressed="true">✉ &nbsp; Send a message</button><button type="button" data-pf-tab="meeting" aria-controls="meeting" aria-pressed="false">▦ &nbsp; Book a meeting</button></div></div>
    <section class="pf-panel pf-compose" id="contact-message" {RV}>{mark()}<h1 id="pf-contact-title">Start a <em>conversation.</em></h1><form id="pf-draft" method="dialog"><label><span>Name</span><input required maxlength="70" placeholder="Name *" name="name" autocomplete="name"></label><label><span>Email</span><input type="email" required maxlength="160" placeholder="Email *" name="email" autocomplete="email"></label><label><span id="pf-sub-label">Subject</span><input name="subject" required maxlength="150" placeholder="Subject *"></label><label><span id="pf-note-label">Message</span><textarea name="message" required maxlength="1800" placeholder="Your message *"></textarea></label><button type="submit">↗ &nbsp; Preview my draft</button><small>Private draft only. Nothing is sent or booked.</small></form><div class="pf-preview" hidden><strong>Draft preview</strong><pre></pre><button type="button" id="pf-copy-draft">Copy this draft</button></div></section>{meeting_picker()}<div class="pf-status" role="status" aria-live="polite"></div></div>'''
SUPPORT=[('₿','Bitcoin','BTC','SAMPLE · BTC'),('♦','Ethereum','ETH','SAMPLE · ETH'),('≋','Solana','SOL','SAMPLE · SOL'),('₹','UPI','UPI','SAMPLE · UPI'),('⌘','GitHub','Profile','iykyk-vedant'),('♧','Coffee break','Treat','SAMPLE · COFFEE')]
def sponsor():
    cards=''
    for i,(icon,title,symbol,token) in enumerate(SUPPORT):
        op=(f'<button class="pf-scan" aria-label="Preview {title} sample tile" data-pf-support="{i}">▦</button>' if i!=4 else '')
        line=(f'<a class="pf-sup-line" href="{GH}"><span>{token}</span><b>↗</b></a>' if i==4 else f'<button class="pf-sup-line" data-pf-copy="{token}"><span>{token}</span><b>▣</b></button>')
        cards+=f'<article class="pf-sup-card" {RV}><div class="pf-sup-head"><i>{icon}</i><div><h3>{title}</h3><p>{"Explore the code." if i==4 else "Illustrative support slot."}</p></div>{op}</div><small>{symbol} · {"Public link" if i==4 else "Preview only"}</small>{line}</article>'
    return f'''<div class="pf pf-sponsor"><div class="pf-sponsor-inner"><div class="pf-sup-row pf-gratitude" {RV}>Glad you stopped by :)</div><section class="pf-sup-row pf-sup-intro" {RV}><h1>Support the work</h1><p>Explore the projects and take a look at the support options. Payment tiles are examples only; this portfolio does not accept transfers.</p></section><div class="pf-sup-grid">{cards}</div></div><dialog id="pf-support-dialog" class="pf-dialog"><button class="pf-close" aria-label="Close" data-pf-close>×</button><h2>Support tile preview</h2><div class="pf-sample-tile" aria-hidden="true">✳</div><p id="pf-support-note"></p><small>Illustration only. Not a payment code.</small></dialog><div class="pf-status" role="status"></div></div>'''
COLORS=['#bd2f45','#ece2d1','#b4c9e4','#4ebc92','#d6b1f0','#e99248','#e363a0','#ffc35d','#afcab7']
NAMES=['Orbit','Loop','Fuse','Kite','Echo','Pulse','Glyph','Tide','Dune','Relay','Pixel','Lunar','Drift','Arc','Cloud','Koi','Form','Bloom','Ray','Aster','Mint','Atlas','Indigo','Flux','Ember','Sprout','Orbit II','Quill']
def drawing(i):
    # Deterministic, locally authored postcard art (not scraped visitor artwork).
    color=COLORS[i%len(COLORS)]; ink='#252229' if i%4 else '#fff0dd'; n=3+i%7
    def pts(r, phase=0, alt=1):
        return ' '.join(f'{100+cos(2*pi*j/n+phase)*(r if j%2==0 else r*alt):.1f},{100+sin(2*pi*j/n+phase)*(r if j%2==0 else r*alt):.1f}' for j in range(n))
    variants=[f'<polygon points="{pts(66,i*.2)}"/><polygon points="{pts(41,i*.2+.32)}"/>','<path d="M24 112q30-89 58-34t43 23 47-31M31 142q30-54 58-29t64-8"/>',f'<ellipse cx="100" cy="100" rx="69" ry="26" transform="rotate({i*11} 100 100)"/><ellipse cx="100" cy="100" rx="26" ry="65" transform="rotate({i*11} 100 100)"/>','<path d="M45 152 71 62 97 127 118 45 145 148"/><path d="M44 156q58 9 118-6"/>','<path d="M39 104q26-53 69-40t50 58q-36 52-87 20t-10-55q29-17 53 10t-4 26"/>',f'<polygon points="{pts(70,.3,.45)}"/><circle cx="100" cy="100" r="12"/>']
    return f'<svg viewBox="0 0 200 200" role="img" aria-label="{NAMES[i]} abstract sketch"><rect width="200" height="200" fill="{color}"/><g fill="none" stroke="{ink}" stroke-width="{6+i%5}" stroke-linecap="round" stroke-linejoin="round" transform="rotate({i%13-6} 100 100)">{variants[i%6]}</g></svg>'
def visitors():
    cards=''.join(f'<article class="pf-sketch-card" {RV}><div class="pf-sketch-art">{drawing(i)}</div><h2>{name} <small>· sample</small></h2><p>Studio sketch {i+1:02d} / {["Shape study","Line rhythm","Orbit notes","Motion test"][i%4]}</p></article>' for i,name in enumerate(NAMES))
    return f'''<div class="pf pf-visitors"><header {RV}><h1 class="pf-sr">Visitor sketchbook</h1><button class="pf-mark-btn" data-pf-draw>⊕ &nbsp; Leave a sketch</button><p>Pick a color, sketch a little and add a note. The gallery starts with sample art; your own drawings stay in this browser.</p></header><div class="pf-sketches" id="pf-sketch-grid">{cards}</div><dialog id="pf-sketch-dialog" class="pf-dialog"><button class="pf-close" data-pf-close aria-label="Close">×</button><h2>Make your mark</h2><form id="pf-sketch-form" method="dialog"><div class="pf-palette">{''.join(f'<button type="button" class="pf-ink" data-pf-ink="{c}" aria-label="Use {c} ink" style="--sw:{c}"></button>' for c in ['#202020','#ffffff','#ed465e','#ff9b24','#f6cc54','#35ac85','#1f8dc7','#764de1','#eb6da8'])}<label>Paper <input type="color" name="paper" value="#dbd9d1"></label></div><canvas width="340" height="300" id="pf-canvas" aria-label="Freehand drawing area. A sketch is optional."></canvas><div class="pf-tools"><label>Width <input type="range" name="width" min="2" max="30" value="9"></label><button type="button" data-pf-tool="undo">Undo</button><button type="button" data-pf-tool="redo">Redo</button><button type="button" data-pf-tool="erase">Eraser</button><button type="button" data-pf-tool="reset">Clear</button></div><label><span>Display name</span><input name="nickname" required maxlength="40" placeholder="Display name"></label><label><span>Short note</span><textarea name="note" maxlength="150" placeholder="Add a short note"></textarea></label><button type="submit">Save to this browser</button><small>No account, upload or public post.</small></form></dialog><div class="pf-status" role="status"></div></div>'''
PAGES={'/about':('About',about()),'/service':('Services',service()),'/contact':('Contact',contact()),'/sponsor':('Support',sponsor()),'/visitors':('Visitors',visitors())}
