"""NIVASA project showcase for the portfolio."""
from html import escape

SHOWCASE = 'https://ethglobal.com/showcase/nivasa-byhq9'
SOURCE = 'https://github.com/iykyk-vedant/Ethglobal-NIVASA'
DEMO = 'https://ethglobal-nivasa.vercel.app/'
VIDEO = 'https://stream.mux.com/02hc19RQkpp00P3vKK4px2XOTpCFWixSLklKPpAzhaIvU/high.mp4'

STEPS = (
    ('Review the documents', 'The issuer uploads property documents. A separate reviewer checks the evidence before any offering can go live.'),
    ('Record buyer rights', 'NIVASA keeps a versioned record of what the demo tokens represent and checks whether a wallet is eligible to receive them.'),
    ('Issue on Hedera Testnet', 'The offering only activates after the approved document and rights fingerprints match the values read back from Hedera.'),
    ('Check what changed', 'New evidence can pause the offering until it is reviewed again. A public verification page lets anyone check the technical record without seeing the private files.'),
)

STACK = (
    ('Next.js, React & TypeScript', 'The web interface and the API that powers the issuer, reviewer, and investor screens.'),
    ('Supabase & PostgreSQL', 'Stores workflow records and keeps uploaded files private. Database rules limit what each role can see or change.'),
    ('Hedera Testnet & Asset Tokenization Studio', 'Issues and manages demo tokens for eligible wallets and stores fingerprints of the approved records, not the original files.'),
    ('0G Private Computer', 'Explains changes that the app has already calculated between two versions of a property record. It can’t approve documents or move tokens.'),
)

SHOTS = (
    ('preview', 'The demo property', 'Start with a fictional Mumbai commercial property and follow it through the app.', 'NIVASA demo homepage showing a sample property and its asset record'),
    ('verify', 'Public verification', 'Anyone can check the recorded offering state against Hedera.', 'NIVASA public verification page for a demo property offering'),
    ('changes', 'Property changes', 'A before-and-after view shows what changed and what needs review.', 'NIVASA property intelligence screen comparing evidence snapshots'),
)

def showcase(breadcrumb, share):
    steps = ''.join(
        f'<li><span aria-hidden="true">0{i}</span><div><h3>{escape(title)}</h3><p>{escape(body)}</p></div></li>'
        for i, (title, body) in enumerate(STEPS, 1)
    )
    stack = ''.join(f'<div><dt>{escape(title)}</dt><dd>{escape(body)}</dd></div>' for title, body in STACK)
    shots = ''.join(
        f'<figure><a href="/assets/nivasa-{key}.webp" aria-label="Open full-size {escape(title)} screenshot">'
        f'<img src="/assets/nivasa-{key}.webp" alt="{escape(alt)}" loading="lazy" decoding="async"></a>'
        f'<figcaption><strong>{escape(title)}</strong><span>{escape(caption)}</span></figcaption></figure>'
        for key, title, caption, alt in SHOTS
    )
    return f"""
<article class="cf-detail nv-case">
  {breadcrumb}
  <header class="nv-hero">
    <div class="nv-intro">
      <img class="nv-logo" src="/assets/nivasa-logo.webp" width="400" height="400" alt="">
      <p class="nv-kicker">CASE STUDY <span>·</span> ETHGLOBAL MUMBAI 2026</p>
      <h1>NIVASA</h1>
      <p class="nv-lead">What should a buyer be able to check before a property-backed token is issued?</p>
      <p class="nv-summary">I built NIVASA to answer that question using a fictional commercial property in Mumbai. It connects the reviewed documents, the rights attached to a demo token, and what was actually recorded on Hedera.</p>
      <div class="nv-actions">
        <a class="nv-primary" href="#nivasa-demo">Watch demo <span aria-hidden="true">↓</span></a>
        <a class="cf-action" href="{DEMO}">Try live demo <span aria-hidden="true">↗</span></a>
        <a class="cf-action" href="{SOURCE}">GitHub <span aria-hidden="true">↗</span></a>
        {share}
      </div>
    </div>
    <dl class="nv-meta">
      <div><dt>Event</dt><dd><a href="{SHOWCASE}">ETHGlobal Mumbai 2026 ↗</a></dd></div>
      <div><dt>My role</dt><dd>Solo builder</dd></div>
      <div><dt>Award</dt><dd class="nv-award">2nd place · Hedera</dd><dd class="nv-muted">Tokenize Anything with Hedera Studios</dd></div>
      <div><dt>Stack</dt><dd class="nv-chips"><span>Next.js</span><span>React</span><span>TypeScript</span><span>Supabase</span><span>Hedera ATS</span><span>0G</span></dd></div>
    </dl>
  </header>
  <section class="nv-section" id="nivasa-demo" aria-labelledby="nv-demo-heading">
    <div class="nv-heading"><p class="nv-kicker">01 / DEMO</p><h2 id="nv-demo-heading">See NIVASA in action</h2></div>
    <video class="nv-film" controls playsinline preload="none" width="1440" height="810" poster="/assets/nivasa-cover.webp" aria-label="NIVASA ETHGlobal demo video">
      <source src="{VIDEO}" type="video/mp4">
      <a href="{SHOWCASE}">Watch the demo on ETHGlobal</a>
    </video>
    <p class="nv-film-note">The original hackathon walkthrough. <a href="{SHOWCASE}">Watch on ETHGlobal ↗</a></p>
    <div class="nv-gallery" aria-label="NIVASA screenshots">{shots}</div>
  </section>
  <section class="nv-section nv-reading" aria-labelledby="nv-problem-heading">
    <div class="nv-heading"><p class="nv-kicker">02 / THE PROBLEM</p><h2 id="nv-problem-heading">A token alone doesn’t tell the whole story</h2></div>
    <p>A token record doesn’t tell you which property documents were reviewed, what rights were recorded, or whether that evidence has changed. NIVASA puts those checks in one workflow. The underlying documents stay private; the public record contains fingerprints people can use to check that the approved records haven’t been swapped.</p>
  </section>
  <section class="nv-section" aria-labelledby="nv-flow-heading">
    <div class="nv-heading"><p class="nv-kicker">03 / THE WORKFLOW</p><h2 id="nv-flow-heading">From documents to public verification</h2></div>
    <ol class="nv-steps">{steps}</ol>
  </section>
  <section class="nv-section" aria-labelledby="nv-stack-heading">
    <div class="nv-heading"><p class="nv-kicker">04 / BUILT WITH</p><h2 id="nv-stack-heading">What each technology does</h2></div>
    <dl class="nv-stack">{stack}</dl>
  </section>
  <section class="nv-section nv-reading" aria-labelledby="nv-takeaway-heading">
    <div class="nv-heading"><p class="nv-kicker">05 / ENGINEERING TAKEAWAY</p><h2 id="nv-takeaway-heading">Plan for an interrupted transaction</h2></div>
    <p>I used a database-backed queue and a background worker for token operations. If a request times out after being sent to Hedera, the worker can check whether it went through before retrying. This separates a lost response from a failed transaction.</p>
    <p class="nv-boundary"><strong>Prototype only.</strong> The demo uses simulated data and Hedera Testnet. It does not verify legal title, create property ownership, or offer an investment.</p>
  </section>
  <nav class="cf-pager" aria-label="More projects"><a href="/works">← All works</a><a href="/works/openattend">Next: OpenAttend →</a></nav>
</article>"""
