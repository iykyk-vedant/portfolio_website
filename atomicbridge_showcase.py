"""AtomicBridge project showcase, based on the Syrus deck and repository."""
from html import escape

VIDEO = 'https://youtu.be/NE1R5SGSbvk'
EMBED = 'https://www.youtube-nocookie.com/embed/NE1R5SGSbvk'
SOURCE = 'https://github.com/CMPN-CODECELL/Syrus7_Local_Claude'

STEPS = (
    ('Agree on the trade', 'The two demo banks agree on the rupee and Singapore dollar amounts, the rate, and the deadline.'),
    ('Lock both payments', 'Each side sets aside its simulated currency tokens on the shared ledger. A hold is not a payment: the other bank cannot spend those tokens yet.'),
    ('Settle together', 'Once both holds and the required endorsements are in place, Fabric commits the two transfers as one ledger operation. That is payment versus payment (PvP).'),
    ('Handle a missed deadline', 'If a hold never arrives or a corridor rule blocks the trade, the demo shows the refusal or expiry path. It releases eligible holds instead of paying one side alone.'),
)
STACK = (
    ('Go chaincode', 'Implements the trade states and the checks that decide when a proposal can be locked, settled, or released.'),
    ('Hyperledger Fabric 2.5', 'Gives participating organizations a shared, permissioned ledger. Endorsement rules control who must approve a transaction; private data collections limit who can read selected details.'),
    ('Node.js & Fabric Gateway SDK', 'Connect the trader and regulator interfaces to the ledger so they can submit requests and check trade status.'),
    ('Docker Compose', 'Runs the local demo network and participant applications without needing any real bank infrastructure.'),
)

def showcase(breadcrumb, share):
    steps = ''.join(
        f'<li><span aria-hidden="true">0{i}</span><div><h3>{escape(title)}</h3><p>{escape(body)}</p></div></li>'
        for i, (title, body) in enumerate(STEPS, 1)
    )
    stack = ''.join(f'<div><dt>{escape(title)}</dt><dd>{escape(body)}</dd></div>' for title, body in STACK)
    return f"""
<article class="cf-detail nv-case ab-case">
  {breadcrumb}
  <header class="nv-hero">
    <div class="nv-intro">
      <p class="nv-kicker">CASE STUDY <span>·</span> SYRUS 7.0</p>
      <h1>AtomicBridge</h1>
      <p class="nv-lead">Exchange rupees and Singapore dollars without either side paying first.</p>
      <p class="nv-summary">AtomicBridge is a hackathon prototype for bank-to-bank settlement. Two banks lock simulated funds on a shared ledger. The ledger moves both payments together, or neither goes through.</p>
      <div class="nv-actions">
        <a class="nv-primary" href="#atomicbridge-demo">Watch demo <span aria-hidden="true">↓</span></a>
        <a class="cf-action" href="{SOURCE}">GitHub <span aria-hidden="true">↗</span></a>
        {share}
      </div>
    </div>
    <dl class="nv-meta">
      <div class="ab-cover"><dt class="cf-sr">Project artwork</dt><dd><img src="/assets/atomicbridge-cover.webp" width="960" height="540" alt=""></dd></div>
      <div><dt>Event</dt><dd>Syrus 7.0 · Fintech</dd></div>
      <div><dt>Team</dt><dd>Local Claude · 1st place</dd></div>
      <div><dt>My contribution</dt><dd>Go and Hyperledger Fabric</dd></div>
      <div><dt>Stack</dt><dd class="nv-chips"><span>Go</span><span>Fabric 2.5</span><span>Node.js</span><span>Docker</span></dd></div>
    </dl>
  </header>
  <section class="nv-section" id="atomicbridge-demo" aria-labelledby="ab-video">
    <div class="nv-heading"><p class="nv-kicker">01 / DEMO</p><h2 id="ab-video">See an INR–SGD trade in the prototype</h2></div>
    <iframe class="nv-film" src="{EMBED}" title="AtomicBridge cross-border settlement demo" width="1280" height="720" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>
    <p class="nv-film-note">Original AtomicBridge walkthrough. <a href="{VIDEO}">Watch on YouTube ↗</a></p>
  </section>
  <section class="nv-section nv-reading" aria-labelledby="ab-problem">
    <div class="nv-heading"><p class="nv-kicker">02 / THE PROBLEM</p><h2 id="ab-problem">One bank can pay before the other does</h2></div>
    <p>Imagine a bank in Mumbai sends rupees before its Singapore counterparty sends dollars. If the second payment misses its deadline, the first bank has already parted with its money. Our prototype tests a different design: put both payments under one settlement rule.</p>
  </section>
  <section class="nv-section" aria-labelledby="ab-flow">
    <div class="nv-heading"><p class="nv-kicker">03 / THE WORKFLOW</p><h2 id="ab-flow">Propose, lock, then settle together</h2></div>
    <ol class="nv-steps">{steps}</ol>
  </section>
  <section class="nv-section" aria-labelledby="ab-tech">
    <div class="nv-heading"><p class="nv-kicker">04 / BUILT WITH</p><h2 id="ab-tech">What each technology does</h2></div>
    <dl class="nv-stack">{stack}</dl>
  </section>
  <section class="nv-section nv-reading" aria-labelledby="ab-limit">
    <div class="nv-heading"><p class="nv-kicker">05 / ENGINEERING TAKEAWAY</p><h2 id="ab-limit">A ledger swap isn’t the same as moving cash</h2></div>
    <p>Both token balances can change together on Fabric. Getting actual currency into or out of a domestic payment system is a separate step. The demo makes that boundary visible instead of pretending a ledger commit is the same as a cash transfer.</p>
    <p class="nv-boundary"><strong>Prototype only.</strong> The currencies, bank accounts, and regulator roles are simulated. No real money moved, and the project was not connected to central banks or live payment rails.</p>
  </section>
  <nav class="cf-pager" aria-label="More projects"><a href="/works">← All works</a><a href="/works/amaze-on-work">Next: Amaze on Work →</a></nav>
</article>"""
