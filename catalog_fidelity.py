"""Portfolio catalogs, case studies, articles and reading shelf. All graphic compositions are original."""
from html import escape as esc
from nivasa_showcase import showcase
from amaze_showcase import showcase as amaze_showcase
from atomicbridge_showcase import showcase as atomicbridge_showcase
from vyapare_showcase import showcase as vyapare_showcase
from corridorflow_showcase import showcase as corridorflow_showcase
from astitva_showcase import showcase as astitva_showcase
from math import cos, sin, pi
import re
import textwrap

PAGES = {}
WT = ['SaaS','Tools','Client Projects','Open Source','Landing Page','Design','Branding']
AT = ['All','AI','Engineering','Design','Business','Mental Models','Psychology','Research','Society','Future','Unfair Advantage']
def slug(t): return re.sub('[^a-z0-9]+','-',t.lower()).strip('-')
# name, category, status, description, stack, written evidence/link, source type.
W=[
('NIVASA',0,'Prototype','A real estate tokenization platform for India that connects property documents with investor rights.','Hedera|Asset Tokenization Studio|0G AI','I built NIVASA solo at ETHGlobal Mumbai 2026. It took second place in the Tokenize Anything with Hedera Studios bounty.','https://ethglobal.com/showcase/nivasa-byhq9'),
('OpenAttend',0,'Academic ERP','An attendance system that keeps working when the network drops and avoids duplicate records when it reconnects.','Java|Spring Boot|React|PostgreSQL|Flyway|IndexedDB|Docker','I built role-based access controls and REST APIs in Spring Boot, with a React interface and PostgreSQL storage. Flyway migrations keep the schema consistent across deployments.','https://github.com/iykyk-vedant/Attandance-ERP-System-VESIT'),
('AtomicBridge',1,'Prototype','A Go and Hyperledger Fabric prototype for cross-border payment settlement.','Go|Hyperledger Fabric|Fintech','Built at Syrus 7.0, the prototype connects the rupee and Singapore dollar sides of a transaction. Endorsement policies govern approvals, while private data collections restrict the visibility of payment details.','https://github.com/CMPN-CODECELL/Syrus7_Local_Claude'),
('Amaze on Work',1,'Prototype','An incident investigation workspace for collecting context and testing a proposed repair in isolation.','AWS|Docker|AgentCore','The team used the Strands Agents SDK and Amazon Bedrock AgentCore to organize incident context. Proposed fixes run in an isolated Docker container so a reviewer can inspect the change alongside its results.','https://github.com/iykyk-vedant/AWS-AFH'),
('VyaparE',1,'Prototype','A feasibility dashboard for local business ideas in rural and semi-urban areas.','Data engineering|Maps|Localization','The interface brings market, population and access indicators together for a local decision instead of comparing national averages.',''),
('Electrolyte Repair Tracker',2,'Internship','A shop-floor application that cut repair tag entry time by 75%, from 160 seconds to 40.','React|Node.js|Express|PostgreSQL|WebSockets|Nginx','During my full-stack internship at Electrolyte Solutions from October 2025 to April 2026, I built the workflow for tag entry, parts consumption and dispatch. The team processed 300+ entries per day and logged more than 20,000 in total.',''),
('WDAudioLex',3,'Merged','Two focused changes to Wikimedia’s WDAudioLex: a privacy page and a contributions language filter.','Wikimedia|Gerrit|Open source','Working through Gerrit kept each change self-contained. The privacy page explains information handling; the language filter makes an existing list easier to navigate.','https://gerrit.wikimedia.org/r/dashboard/iyiyk-vedant'),
('Vercel CLI investigation',3,'Contribution','A Go build failed in the Vercel CLI when a project used vendored dependencies.','Go|Vercel CLI|Debugging','I investigated the failure reported in issue #12350 and proposed a fix in PR #15837. The maintainers used that work to shape their final patch.','https://github.com/vercel/vercel/pull/15837'),
]
# Illustrative projects are visibly labelled in both the grid and the detail page.
samples=[
(2,'Shift Ledger','A handoff notebook for the next workshop shift.','Operations'),
(2,'Night Desk','A compact dashboard for a small support team.','Support'),
(3,'Glyph Table','An index for comparing icon shapes at small sizes.','Icons'),
(3,'Changelog Press','Turning a series of releases into a browsable archive.','Documentation'),
(3,'Patch Window','A timeline for reviewing maintenance changes.','Maintenance'),
(3,'Port Notes','A compact reference for local development services.','Tooling'),
(4,'Monsoon Index','A landing-page study for a field-data collection tool.','Web design'),
(4,'Northline','A product page about long-distance rail journeys.','Travel'),
(4,'Paper Circuit','A launch-page study for an electronics notebook.','Editorial'),
(4,'Echo Chamber','A listening-room interface built around a single waveform.','Sound'),
(4,'Soft Signal','A minimal storefront concept for modular desk lighting.','Product design')]
for cat,name,desc,tag in samples:
    W.append((name,cat,'Design study',desc,tag+'|Concept|Sample','This is an illustrative portfolio slot, not a shipped product or client engagement. The design study asks a narrow question: '+desc.rstrip('.').lower()+'.',''))

# Title, path, filter indices, editorial seed; sample entries are marked in the byline.
A=[
('Making repair tag entry four times faster','repair-workflow',[2,3,4],'At Electrolyte Solutions, each repair started with a tag. Entering one took 160 seconds. With the shop floor handling more than 300 entries a day, that first step was worth fixing. The new workflow cut it to 40 seconds.'),
('Two focused patches in Wikimedia Gerrit','wikimedia-review',[2,8],'A privacy page and a language filter made sense as two changes. The first clarified information handling. The second changed how people find contributions. Reviewers could assess one decision without having to take the other along with it.'),
('When do both sides of a payment settle?','atomic-settlement',[2,4,7],'AtomicBridge models a rupee payment and a Singapore dollar payment as two sides of one settlement. In Fabric, an endorsement policy answers who must approve the transaction; private data collections answer who can see the details. Those are different questions.'),
('The map is not the queue','map-and-queue',[2,5],'A tidy system diagram says where a message can go. A queue tells a less convenient story about where it is right now. Looking at both prevents a clean drawing from disguising a stalled request.'),
('An interface for the next shift','next-shift',[3,8],'A handoff screen should answer what changed, what is unfinished and who has the next decision. Everything else can wait until someone asks for detail.'),
('What an AI incident summary leaves out','incident-summary',[1,2],'A summary can group related events; it cannot decide which observation would rule out a hypothesis. Keep the raw event close enough that a reviewer can challenge the conclusion.'),
('Why a smaller benchmark can be harder to fool','small-benchmarks',[7,2],'One carefully chosen example can expose a regression that disappears in the average. Preserve the ordinary case, the boundary and the case that first surprised you.'),
('A decision log for one person','decision-log',[5,6],'Writing down a decision preserves the options you rejected. That context is usually more useful than a long retrospective written after everyone knows the outcome.'),
('Make the empty state earn its space','empty-states',[3,6],'An empty list can mean nothing exists, the filter is too narrow, or the data has not loaded. A screen should distinguish those cases before asking someone to try again.'),
('An audit trail is a user interface','audit-interface',[2,8],'A log built only for storage is hard to question. Useful entries keep the actor, action and outcome together so another person can reconstruct the sequence.'),
('Measuring the work before automating it','before-automation',[1,4],'Measure a recurring task at the place where people actually perform it. An impressive automation may save only the shortest step of a longer routine.'),
('A field guide to reversible choices','reversible-choices',[5,9],'A reversible decision deserves a different process from a one-way migration. Mark the point of no return before the meeting, not after deployment.'),
('The quiet value of reproducible examples','reproducible-examples',[7,10],'A small reproducible example lets two people start from the same observation. That is a better opening for a technical conversation than debating whose explanation sounds more likely.'),
('Naming a state makes a bug easier to see','naming-state',[2,3],'Pending is too broad if it covers a request that has not been sent and one awaiting a response. Distinct names give the interface distinct promises to keep.'),
('What makes a metric worth keeping?','useful-metrics',[4,7],'Before keeping a chart, name a decision that would change if its value doubled. If no one can think of one, the chart may be decoration.'),
('Build a smaller feedback loop','feedback-loop',[6,10],'Changing one thing at a time can feel slow until something goes wrong. Short feedback loops reduce the time spent deciding which of five changes caused the surprise.'),
('A local-first sketchbook for software','local-sketchbook',[9,3],'A notebook that works offline is useful not because disconnection is special, but because editing can be immediate. Sync can happen on a separate schedule.'),
('Who reads your error message next?','error-messages',[3,8],'The next reader of an error may be the person using the software, not the maintainer. Give them an action they can take and an identifier they can share.'),
('The last mile of a model prediction','model-output',[1,9],'A prediction becomes useful only when an interface makes clear what the number means and what action, if any, follows from it.'),
('Read the maintenance budget first','maintenance-budget',[4,10],'Choosing a tool also means choosing what someone will be responsible for updating. A small team should evaluate that obligation alongside the first demo.'),
('A better question for code review','review-question',[2,5],'Asking which behavior changed gives a review a useful boundary. Asking whether the code looks good invites a discussion without a stopping point.'),
('Interfaces remember our assumptions','interface-assumptions',[6,8],'When the only available path assumes a perfect input, an ordinary mismatch looks like a user mistake. The design should make recovery possible without starting over.'),
('Tomorrow’s developer tools need an undo button','undo-button',[1,9],'When a tool proposes a change, a preview gives people the information to decide. A dependable undo path makes an incorrect decision less expensive.'),
]

B=[
('The Pragmatic Programmer','David Thomas & Andrew Hunt'),('Designing Data-Intensive Applications','Martin Kleppmann'),('The Design of Everyday Things','Don Norman'),('The Mythical Man-Month','Frederick P. Brooks Jr.'),
('Code','Charles Petzold'),('The Algorithm Design Manual','Steven S. Skiena'),('A Philosophy of Software Design','John Ousterhout'),('The Cathedral and the Bazaar','Eric S. Raymond'),
('The C Programming Language','Brian Kernighan & Dennis Ritchie'),('The Practice of Programming','Brian Kernighan & Rob Pike'),('The Go Programming Language','Alan Donovan & Brian Kernighan'),('Programming Pearls','Jon Bentley'),
('Structure and Interpretation of Computer Programs','Harold Abelson & Gerald Jay Sussman'),('The Art of Unix Programming','Eric S. Raymond'),('Peopleware','Tom DeMarco & Timothy Lister'),('Working Effectively with Legacy Code','Michael Feathers'),
('The Architecture of Open Source Applications','Amy Brown & Greg Wilson, editors'),('Pro Git','Scott Chacon & Ben Straub'),('The Phoenix Project','Gene Kim, Kevin Behr & George Spafford'),('Release It!','Michael T. Nygard'),
('Building Microservices','Sam Newman'),('Refactoring','Martin Fowler'),('Patterns of Enterprise Application Architecture','Martin Fowler'),('Domain-Driven Design','Eric Evans'),
('The Linux Command Line','William Shotts'),('Understanding the Linux Kernel','Daniel P. Bovet & Marco Cesati'),('Database Internals','Alex Petrov'),('The Little Schemer','Daniel P. Friedman & Matthias Felleisen'),
('The Visual Display of Quantitative Information','Edward Tufte'),('Envisioning Information','Edward Tufte'),('The Elements of Typographic Style','Robert Bringhurst'),('Thinking with Type','Ellen Lupton'),
('Don’t Make Me Think','Steve Krug'),('The Design of Web APIs','Arnaud Lauret'),('API Design Patterns','JJ Geewax'),('The Nature of Code','Daniel Shiffman'),
('The Creative Act','Rick Rubin'),('A Pattern Language','Christopher Alexander and collaborators'),('How Buildings Learn','Stewart Brand'),('The Timeless Way of Building','Christopher Alexander'),
('The Sciences of the Artificial','Herbert A. Simon'),('The Humane Interface','Jef Raskin')]
Q=[
'An error that says what survived is more useful than one that only says what failed.',
'A screenshot is a record of a moment. A test is a way back to it.',
'If the first thing a new contributor reads is an exception to the instructions, fix the instructions.',
'Build the shortest path from a question to the evidence that answers it.',
'The best place for a progress indicator is wherever someone first starts wondering if the button worked.',
'A deployment is not finished until someone other than its author can tell whether it succeeded.',
'A fast interface gives a response. A good interface makes that response understandable.',
'Start a prototype with the decision it needs to help someone make.',
'One carefully named field can replace an entire page of explanation.',
'When a process disappears into automation, give its history somewhere visible to live.',
'Before adding another permission, ask who will notice when it needs to be removed.',
'The work that changes every week should be easy to replace. The work that rarely changes should be easy to find.',
'An example earns its place in the docs by answering a question the prose cannot.',
'Look for the step people repeat, not just the screen where they spend the longest.',
'If a design only works with clean data, you have drawn a diagram rather than designed a workflow.',
'The most useful review comment identifies a choice, not just a line number.',
'A demo shows the happy path. A handoff needs to show the way back.',
'The distance between seeing a number and knowing what to do about it is a design problem.',
'Give every background task a way to explain what it is waiting for.',
'A short issue with a reproducible example is often kinder than a long issue with a perfect theory.',
'Write the rollback note while the deployment still feels obvious.',
'When two people disagree about a system, draw the boundary each of them has in mind.',
'A local copy of the instructions is useful only if someone knows how to tell when it went stale.',
'Turn a broad improvement into one behavior that a reviewer can observe.',
'A small dashboard that answers one question beats a large one that invites ten guesses.',
'Think of a form as a conversation with someone who cannot ask a follow-up question.',
'Good prototypes make the uncertain parts easier to see.']
def head(title):
    return '<header class="cf-heading"><h1>'+esc(title)+'</h1><i aria-hidden="true"></i></header>'
def tabrow(items):
    return '<div class="cf-tabs" role="group" aria-label="Filter collection">' + ''.join(f'<button type="button" class="cf-tab" data-cf-filter="{i}" aria-pressed="{str(i==0).lower()}">{esc(t)}</button>' for i,t in enumerate(items))+'</div>'
def svg(content,box='0 0 640 360'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">{content}</svg>'
def txt(x,y,s,size=14,color='#eee',anchor='start',weight=600,font='Arial, sans-serif'):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="{font}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}">{esc(s)}</text>'
def rect(x,y,w,h,fill,rx=0):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>'
def line(x1,y1,x2,y2,col,w=1):return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{col}" stroke-width="{w}" fill="none"/>'
def ring(x,y,rx,ry,stroke,sw=1):return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{stroke}" stroke-width="{sw}"/>'
def poly(pts,fill,stroke='none',sw=1):return '<polygon points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)+f'" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def gradients(uid,top,bottom):
    return f'<defs><linearGradient id="{uid}" x2="0%" y2="100%"><stop stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient></defs>'
# Preserve existing study illustrations when the project order changes.
STUDY_ART_SEEDS = {
    'Shift Ledger': 16,
    'Night Desk': 17,
    'Glyph Table': 18,
    'Changelog Press': 19,
    'Patch Window': 20,
    'Port Notes': 21,
    'Monsoon Index': 22,
    'Northline': 23,
    'Paper Circuit': 24,
    'Echo Chamber': 25,
    'Soft Signal': 26,
}
def project_art(i,name):
    i = STUDY_ART_SEEDS.get(name, i)
    if name == 'Astitva':
        return '<svg viewBox="0 0 480 270" aria-hidden="true"><rect width="480" height="270" fill="#faf3e4"/><image href="/assets/astitva-cover.webp" x="48" y="7" width="384" height="256"/></svg>'
    if name == 'CorridorFlow':
        return '<svg viewBox="0 0 480 270" aria-hidden="true"><rect width="480" height="270" fill="#fff"/><image href="/assets/corridorflow-cover.webp" x="20" y="61" width="440" height="148"/></svg>'
    # An original laptop study housing a distinct miniature interface for each case.
    ink=['#9dada1','#b5a9d5','#67c8bc','#c9b07a','#a4accf','#d4aca2'][i%6]
    id=f'work-shade-{i}'; base=gradients(id,'#e2e1df','#131313')+rect(0,0,640,360,f'url(#{id})')
    base+=rect(120,44,400,264,'#161616',12)+rect(126,50,388,248,'#080a0d',7)
    base+=rect(131,55,378,12,'#18191c',2)+''.join(f'<circle cx="{137+j*5}" cy="61" r="1.2" fill="#888"/>' for j in range(3))
    base+=rect(134,72,372,218,'#101115')+txt(145,86,'◈   '+name.upper(),6,ink)+txt(495,86,'WORKSPACE   /   01',5,'#acacac','end')
    if i%3==0:
        base+=txt(319,129,name[:24],min(36,450/max(1,len(name))),ink,'middle',700,'Georgia, serif')
        base+=txt(319,147,'PROPERTY DOCUMENTS  /  INVESTOR RIGHTS' if i==0 else 'A FIELD GUIDE  /  PROJECT OVERVIEW',5,'#b9b9b9','middle')+line(208,157,430,157,'#35383b')
        for j in range(3):
            x=156+j*111;base+=rect(x,176,104,91,'#202224',4)+txt(x+8,189,(['PROPERTY','ISSUANCE','INVESTORS'] if i==0 else ['INDEX / 01','RECORD / 02','STATUS / 03'])[j],5,ink)
            for k in range(6):base+=rect(x+10+k*13,246-((i+j*9+k*7)%30),8,6+((i+j*9+k*7)%30),ink if k==j+2 else '#585d60',1)
    elif i%3==1:
        base+=rect(139,96,59,185,'#202127',4)
        for k in range(6):base+=rect(148,115+k*23,30+(k*5)%14,3,ink if k==1 else '#69696b',1)
        base+=txt(209,121,name,17,'#eee')+txt(210,138,'ATTENDANCE  /  OFFLINE SYNC' if i==1 else 'SYSTEM OVERVIEW / CURRENT WINDOW',5,ink)
        for k in range(3):base+=rect(209+k*96,150,87,34,'#242529',4)+txt(217+k*96,172,(['Queue','Retry','Sync'] if i==1 else ['64.8%','12 ms','03'])[k],12,ink)
        for k in range(4):base+=line(212,204+k*18,492,204+k*18,'#313236')
        for k in range(30):base+=line(212+k*9,231+19*sin(k*.4+i),221+k*9,231+19*sin((k+1)*.4+i),ink,2)
    else:
        base+=txt(152,123,name,23,'#eee')+txt(153,140,'SHOP FLOOR  /  REPAIR WORKFLOW' if i==5 else 'TRANSACTION JOURNAL  /  EXPERIMENT',5,ink)
        for k in range(6):
            y=154+k*20;base+=rect(149,y,343,16,'#202327' if k%2==0 else '#17191d',2)+txt(157,y+10,f'{k+1:02}  /   '+(['tag entry','serial check','repair','parts consumption','BOM check','dispatch'] if i==5 else ['prepare','endorse','verify','collect','settle','record'])[k],6,'#ddd')+rect(443,y+5,38,7,ink,3)
    base+=poly([(89,306),(551,306),(548,313),(537,316),(103,316),(91,313)],'#b2b2b2')+rect(284,306,72,4,'#6b6b6b',2)
    return svg(base)
def editorial_art(i):
    # Original graphic-print covers: engraved topographies, orbits, steps, towers, optical folds.
    light=i%4 in (1,3); bg=('#c9c8c3' if light else '#202426'); fg='#16191a' if light else '#d4d3cb'; mid='#7d7f7d'; accent=['#bad2b6','#dfd0ac','#aaa8c8','#b8cfd0'][i%4]
    b=rect(0,0,640,360,bg); kind=i%8
    if kind==0:
        for j in range(68):
            y=106+j*4; pts=[(x, y+sin(x*.015+j*.023)*24-82*max(0,1-abs(x-370-j*.16)/220)**1.5) for x in range(-10,660,8)]
            b+='<polyline fill="none" stroke="'+fg+'" stroke-width="1.1" points="'+' '.join(f'{x},{y:.1f}' for x,y in pts)+'"/>'
        b+=ring(430,85,43,43,accent,2)
    elif kind==1:
        for j in range(38):b+=f'<g transform="rotate({j*4.8} 320 175)">'+ring(320,175,155-j*.9,30+j*.6,fg,1.4)+'</g>'
    elif kind==2:
        for j in range(21):
            x=50+j*22; y=211+38*sin(i+j*.39);b+=poly([(x,y),(x+54,y-34),(x+103,y-7),(x+49,y+26)],accent,fg)+poly([(x,y),(x+49,y+26),(x+49,y+70),(x,y+44)],'#434646',fg)+poly([(x+49,y+26),(x+103,y-7),(x+103,y+37),(x+49,y+70)],'#161819',fg)
    elif kind==3:
        for j in range(23):
            x=78+j*16;y=83+sin(j*.34+i)*47;b+=poly([(x,y),(x+117,y-49),(x+117,y+126),(x,y+190)],bg,fg,1.3)
        b+=rect(77,282,83,3,fg)
    elif kind==4:
        for j in range(18):
            x=39+j*31;y=198+42*sin(j*.5+i)
            b+=rect(x,y,19,152-37*sin(j*.5+i),fg)+line(x+2,y+8,x+15,y+8,bg,1)
        for j in range(26):b+=ring(376,128,54+j*3,10+j*3,accent,.7)
    elif kind==5:
        for a in range(10):
            for c in range(16):
                x=54+c*36;y=43+a*30;r=2+8*(1+sin(a*.65+c*.4+i))*.5
                b+=f'<circle cx="{x}" cy="{y}" r="{r:.1f}" fill="{fg}"/>'
    elif kind==6:
        for j in range(49):
            a=j*2*pi/48;x=320+152*cos(a);y=175+132*sin(a);b+=line(x,y,320+177*cos(a*3+.4),176+141*sin(a*3+.4),accent,1.35)
        b+=ring(320,175,153,132,fg,2)
    else:
        for j in range(35):
            y=33+j*8;b+=poly([(53,y),(225,y+sin(j*.16)*63),(380,y-31),(585,y+7),(585,y+11),(380,y-27),(225,y+sin(j*.16)*63+4),(53,y+4)],fg)
    b+=txt(20,24,'FIELDNOTES     /     GRAPHIC SERIES',8,fg)+txt(620,340,f'FIG. {i+1:02}',9,fg,'end')
    return svg(b)
def book_art(i,title,author):
    bg=['#dad7cd','#171819','#c6c9c2','#4b4c49','#131718','#e2ded4'][i%6]
    fg=['#141516','#edeadd','#151719','#f1f0e9','#e3e5dc','#1e2224'][i%6]
    x=218;b=rect(0,0,x,328,bg)+line(7,0,7,328,'#767772',1)
    b+=txt(18,19,'REFERENCE  /  LIBRARY',6,fg)+txt(200,19,f'{i+1:02}',7,fg,'end')
    lines=textwrap.wrap(title.upper(),width=12,break_long_words=False)
    for j,part in enumerate(lines[:5]):
        b+=txt(17,54+j*25,part,min(23,278/max(1,len(part))),fg,weight=760,font='Georgia, serif' if i%3==0 else 'Arial, sans-serif')
    top=max(114,59+len(lines[:5])*25); cy=top+(278-top)*.54
    if i%4==0:
        for j in range(19):b+=ring(114,cy,13+j*3.5,4+j*2.45,fg,1.2)
    elif i%4==1:
        for j in range(15):b+=poly([(17+j*11,top+3),(29+j*11,top+3),(65+j*7,273),(61+j*7,273)],fg)
    elif i%4==2:
        for j in range(10):b+=poly([(19+j*13,top+24),(39+j*13,top+11),(100+j*9,268),(83+j*9,278)],fg)
    else:
        for j in range(16):b+=f'<g transform="rotate({j*12} 108 {cy})">'+ring(108,cy,51,10,fg,1)+'</g>'
    b+=line(17,294,200,294,fg,.7)+txt(17,309,author[:38].upper(),min(8,274/max(len(author),1)),fg)
    return svg(b,'0 0 218 328')
def card(mode,i,title,route,groups,art,status=''):
    meta=f'<small><i></i>{esc(status)}</small>' if status else ''
    initial=0 in groups
    return (f'<a class="cf-item cf-card cf-{mode}-card" href="{route}" data-cf-groups="{" ".join(map(str,groups))}"'+('' if initial else ' hidden')+
            f'><div class="cf-visual">{art}</div><div class="cf-caption"><h2>{esc(title)}</h2>{meta}<span class="cf-open" aria-hidden="true">✦</span></div></a>')
def shell(kind,title,tabs,body):
    return f'<section class="cf-catalog cf-{kind}" data-cf-catalog>{head(title)}{tabrow(tabs)}{body}<span class="cf-sr" role="status" data-cf-status></span></section>'
def tokens(tags):
    return '<div class="cf-tags">'+''.join('<span>'+esc(t)+'</span>' for t in tags)+'</div>'
def crumb(name,route,title):
    return f'<nav class="cf-crumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="{route}">{name}</a><span>/</span><span>{esc(title)}</span></nav>'
def share(): return '<button type="button" class="cf-action" data-cf-share aria-label="Share this page"><span aria-hidden="true">↥</span> Share</button><span class="cf-sr" role="status" data-cf-status></span>'
def bodyp(h,p):return '<h2>'+esc(h)+'</h2><p>'+esc(p)+'</p>'
def case(i,w):
    title,cat,status,desc,tags,explain,url=w
    if title == 'Astitva':
        return astitva_showcase(crumb('Works', '/works', title), share())
    if title == 'CorridorFlow':
        return corridorflow_showcase(crumb('Works', '/works', title), share())
    if i == 0:
        return showcase(crumb('Works', '/works', title), share())
    if i == 2:
        return atomicbridge_showcase(crumb('Works', '/works', title), share())
    if i == 3:
        return amaze_showcase(crumb('Works', '/works', title), share())
    if i == 4:
        return vyapare_showcase(crumb('Works', '/works', title), share())
    link='' if not url else '<a class="cf-action" href="'+esc(url)+'">'+('↗ Showcase' if 'ethglobal' in url else ('↗ Gerrit' if 'gerrit' in url else '⌘ Source'))+'</a>'
    paragraphs=bodyp('Project overview',explain)
    if i==1:
        paragraphs+=bodyp('When the connection drops','The browser queues attendance submissions in IndexedDB. Once the connection returns, OpenAttend retries the queued requests automatically, without asking the user to enter attendance again.')
        paragraphs+=bodyp('When the same request arrives twice','A request can succeed on the server even if the browser never receives the response. I combined the fields that identify an attendance record into a natural key and used SHA-256 hashing to detect repeat submissions. The server can reject the duplicate instead of creating a second record.')
    elif i==5:
        paragraphs+=bodyp('Two operators, one serial number','I fixed a race condition that let concurrent users enter the same serial number. WebSockets synchronized updates in real time, and PostgreSQL validation flagged parts that did not match the bill of materials before dispatch.')
        paragraphs+=bodyp('From review to the shop floor','I coordinated Git reviews and resolved merge conflicts for a three-person team. I also deployed the application on the internal network behind an Nginx reverse proxy with HTTPS.')
    elif i==7:
        paragraphs+='<h2>Review the change</h2><p><a href="https://github.com/vercel/vercel/issues/12350">Issue #12350</a> describes the failure. <a href="https://github.com/vercel/vercel/pull/15837">PR #15837</a> shows my proposed change and the review discussion.</p>'
    elif i<8:paragraphs+=bodyp('The engineering question',desc)
    else:paragraphs+=bodyp('Design direction','The thumbnail above is an original interface sketch for this concept. It is a stand-in for a future project write-up, rather than a screenshot of a production deployment.')
    nxt='/works/'+slug(W[(i+1)%len(W)][0])
    cover = project_art(i,title)
    return ('<article class="cf-detail cf-case">'+crumb('Works','/works',title)+f'<header class="cf-detail-head"><h1>{esc(title)}</h1><p>{esc(desc)}</p></header>'+
        f'<div class="cf-toolbar"><span class="cf-state"><i></i>{esc(status)}</span><div>{link}{share()}</div></div><div class="cf-cover">{cover}</div>'+tokens(tags.split('|'))+
        '<div class="cf-prose">'+paragraphs+'</div><div class="cf-pager"><a href="/works">← All works</a><a href="'+nxt+'">Next project →</a></div></article>')
def article(i,a):
    title,key,groups,body=a
    if i<3:
        extra=[
            ('A faster form still has to be correct','When two operators entered the same serial number, both entries could get through. I used WebSockets to synchronize their work in real time and added a check against the bill of materials so the team could catch a parts mismatch before dispatch.'),
            ('Give the reviewer a boundary','A language selector can be checked against the existing list. A privacy page can be checked against the project’s information practices. Combining them would not make either check easier.'),
            ('Separate permission from privacy','Endorsement determines which organizations must approve a transaction. A private data collection limits who receives particular data. Treating one as a replacement for the other leaves an important question unanswered.'),
        ][i]
        label='Project note'
    else:
        label='Sample editorial'
        extra=('A question to take away',[
            'Pick one familiar workflow and find the place where this idea changes a real decision. A concrete example is a better test of the idea than a polished diagram.',
            'What would someone unfamiliar with the workflow need to see to reach the same conclusion? Sketch that view before changing the implementation.',
            'Look at the last time the process failed. Which piece of evidence would have helped someone recognize the problem one step earlier?',
            'Try describing the problem without naming the tool. If the question still makes sense, the design can be evaluated independently of the first implementation.',
        ][i%4])
    nxt=A[(i+1)%len(A)][1]
    return ('<article class="cf-detail cf-article">'+crumb('Articles','/articles',title)+f'<header class="cf-detail-head"><h1>{esc(title)}</h1></header>'+
      '<div class="cf-toolbar"><div class="cf-author"><b>VG</b><span>Vedant Gharat<small>Dec 2026 · 1 min read · '+label+'</small></span></div>'+share()+'</div>'+
      '<div class="cf-cover">'+editorial_art(i)+'</div>'+tokens([AT[g] for g in groups])+f'<div class="cf-prose"><p>{esc(body)}</p>'+bodyp(*extra)+'</div><div class="cf-pager"><a href="/articles">← All articles</a><a href="/articles/'+nxt+'">Next article →</a></div></article>')
W.append(('CorridorFlow',0,'Prototype','A cross-border trade workflow from proposal and approval to PayPal Sandbox funding and test-ledger settlement.','PayPal Sandbox|Hyperledger Fabric|React','A PayPal AI Hackathon prototype.','https://github.com/iykyk-vedant/Paypal-Hackathon'))
W.append(('Astitva',0,'Published SDK','A Solana registry for property evidence, placement records, and distribution receipts, with a published TypeScript SDK.','Solana|Anchor|Rust|TypeScript','Dev3pack Global Hackathon project.','https://github.com/iykyk-vedant/Astitva-Solana_RWA_Protocal'))
works=''; articles=''
for i,w in enumerate(W):
    route='/works/'+slug(w[0]);PAGES[route]=(w[0],case(i,w))
    works+=card('work',i,w[0],route,[w[1]],project_art(i,w[0]),w[2])
for i,a in enumerate(A):
    route='/articles/'+a[1];PAGES[route]=(a[0],article(i,a))
    articles+=card('article',i,a[0],route,[0]+a[2],editorial_art(i))
PAGES['/works']=('Works',shell('works','Works',WT,'<div class="cf-grid">'+works+'</div><p class="cf-empty" hidden>No projects in this category yet.</p>'))
PAGES['/articles']=('Articles',shell('articles','Articles',AT,'<div class="cf-grid">'+articles+'</div>'))
books='<div class="cf-books" data-cf-panel="0">'+''.join(f'<article class="cf-book cf-item"><div class="cf-book-cover">{book_art(i,t,a)}</div><h2>{esc(t)}</h2><p>by {esc(a)}</p></article>' for i,(t,a) in enumerate(B))+'<p class="cf-footnote">Reference shelf · Original cover studies, not official book covers.</p></div>'
quotes='<div class="cf-quotes" data-cf-panel="1" hidden>'+''.join(f'<article id="perspective-{i}" class="cf-quote cf-item"><p>{esc(q)}</p><div><small>~ Field notes</small><button type="button" data-cf-download aria-label="Download perspective {i}" title="Download perspective">↓</button><button type="button" data-cf-quote-share aria-label="Share perspective {i}" title="Share perspective">↥</button></div></article>' for i,q in enumerate(Q,1))+'</div>'
PAGES['/collection']=('Collection',shell('collection','Collection',['Books','Perspectives'],books+quotes))
