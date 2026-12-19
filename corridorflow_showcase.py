"""CorridorFlow: PayPal AI Hackathon project case study."""
from html import escape

DEVPOST = 'https://devpost.com/software/corridorflow'
SOURCE = 'https://github.com/iykyk-vedant/Paypal-Hackathon'
VIDEO = 'https://www.youtube.com/watch?v=W7flyu8yuN0'
EMBED = 'https://www.youtube-nocookie.com/embed/W7flyu8yuN0'

STEPS = (
    ('Propose the trade', 'A bank operator enters the trade terms and an illustrative exchange rate. The other bank can review the same proposal.'),
    ('Review the checks', 'The app runs explicit demo rules. An optional Gemini explanation helps the operator understand the result; it cannot approve the trade.'),
    ('Accept and capture a test payment', 'The counterparty accepts the proposal. The proposing bank then captures a PayPal Sandbox order, or runs the clearly labeled funding simulation.'),
    ('Confirm settlement and inspect the record', 'With the Fabric integration enabled, a verified Sandbox capture unlocks the option to submit settlement. An authorized operator still confirms it. The dashboard shows the trade, payment, and ledger activity as separate records.'),
)
STACK = (
    ('React, TypeScript, Vite & AG Grid', 'Build the operator dashboard for reviewing proposals, approvals, and trade activity.'),
    ('Node.js, Express & PostgreSQL', 'The API manages sessions, permissions, and workflow checks. PostgreSQL can persist trades and receipts; the local demo has an in-memory fallback.'),
    ('PayPal Orders API', 'Creates and captures Sandbox payment orders so funding can be shown and verified separately from ledger settlement.'),
    ('Go & Hyperledger Fabric Gateway', 'Connect the application to a separately configured test ledger. Go chaincode governs the ledger-side trade actions.'),
    ('Gemini, Elasticsearch & Zapier', 'Optional integrations provide plain-English explanations, activity search, and notifications. They do not authorize payments.'),
)

def showcase(breadcrumb, share):
    steps = ''.join(
        f'<li><span aria-hidden="true">0{i}</span><div><h3>{escape(title)}</h3><p>{escape(body)}</p></div></li>'
        for i, (title, body) in enumerate(STEPS, 1)
    )
    stack = ''.join(f'<div><dt>{escape(title)}</dt><dd>{escape(body)}</dd></div>' for title, body in STACK)
    return f"""
<article class="cf-detail nv-case corridor-case">
  {breadcrumb}
  <header class="nv-hero">
    <div class="nv-intro">
      <p class="nv-kicker">CASE STUDY <span>·</span> PAYPAL AI HACKATHON</p>
      <h1>CorridorFlow</h1>
      <p class="nv-lead">Follow a cross-border trade from proposal to approval, test payment, and settlement.</p>
      <p class="nv-summary">CorridorFlow gives two bank teams one place to review a trade, record who approved it, check that a test payment was captured, and see what happened on the test ledger.</p>
      <div class="nv-actions">
        <a class="nv-primary" href="#corridorflow-demo">Watch demo <span aria-hidden="true">↓</span></a>
        <a class="cf-action" href="{DEVPOST}">Devpost <span aria-hidden="true">↗</span></a>
        <a class="cf-action" href="{SOURCE}">GitHub <span aria-hidden="true">↗</span></a>
        {share}
      </div>
    </div>
    <dl class="nv-meta">
      <div class="corridor-cover"><dt class="cf-sr">Project artwork</dt><dd><img src="/assets/corridorflow-cover.webp" alt=""></dd></div>
      <div><dt>Event</dt><dd><a href="https://paypalaihackathon.devpost.com/">PayPal AI Hackathon ↗</a></dd></div>
      <div><dt>Creator</dt><dd>Vedant Gharat</dd></div>
      <div><dt>Status</dt><dd>Hackathon prototype</dd></div>
      <div><dt>Stack</dt><dd class="nv-chips"><span>React</span><span>TypeScript</span><span>Express</span><span>PayPal Sandbox</span><span>Hyperledger Fabric</span></dd></div>
    </dl>
  </header>
  <section class="nv-section" id="corridorflow-demo" aria-labelledby="corridor-video">
    <div class="nv-heading"><p class="nv-kicker">01 / DEMO</p><h2 id="corridor-video">See a trade move through the prototype</h2></div>
    <iframe class="nv-film" src="{EMBED}" title="CorridorFlow PayPal AI Hackathon demo" width="1280" height="720" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>
    <p class="nv-film-note">Original submission walkthrough. <a href="{VIDEO}">Watch on YouTube ↗</a> · <a href="{DEVPOST}">View on Devpost ↗</a></p>
  </section>
  <section class="nv-section nv-reading" aria-labelledby="corridor-problem">
    <div class="nv-heading"><p class="nv-kicker">02 / THE PROBLEM</p><h2 id="corridor-problem">A payment receipt doesn’t tell you where the trade stands</h2></div>
    <p>Approvals, payment records, and ledger actions happen in different systems. A payment can succeed while settlement is still pending or needs attention. CorridorFlow brings those records into one view so an operator doesn’t have to infer the state of the trade from a single receipt.</p>
  </section>
  <section class="nv-section" aria-labelledby="corridor-flow">
    <div class="nv-heading"><p class="nv-kicker">03 / THE WORKFLOW</p><h2 id="corridor-flow">From proposal to settlement review</h2></div>
    <ol class="nv-steps">{steps}</ol>
  </section>
  <section class="nv-section" aria-labelledby="corridor-tech">
    <div class="nv-heading"><p class="nv-kicker">04 / BUILT WITH</p><h2 id="corridor-tech">What each technology does</h2></div>
    <dl class="nv-stack">{stack}</dl>
  </section>
  <section class="nv-section nv-reading" aria-labelledby="corridor-takeaway">
    <div class="nv-heading"><p class="nv-kicker">05 / ENGINEERING TAKEAWAY</p><h2 id="corridor-takeaway">Show what succeeded without hiding what didn’t</h2></div>
    <p>PayPal capture and Fabric settlement are separate operations, not one all-or-nothing transaction. If a ledger step fails after funding, the operator can see what completed and what still needs reconciliation. That distinction is the point of the prototype.</p>
    <p class="nv-boundary"><strong>Prototype only.</strong> Exchange rates and risk checks are illustrative. The project does not move real money, provide live FX quotes, or perform official compliance screening.</p>
  </section>
  <nav class="cf-pager" aria-label="More projects"><a href="/works">← All works</a><a href="/works/nivasa">Next: NIVASA →</a></nav>
</article>"""
