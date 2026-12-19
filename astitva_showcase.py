"""Astitva's Dev3pack showcase and npm SDK case study."""
from html import escape

SHOWCASE = 'https://app.dev3pack.xyz/hackathon/projects/jx74hw7dt1k1dkxrrg67dk30g98k4n1r'
SOURCE = 'https://github.com/iykyk-vedant/Astitva-Solana_RWA_Protocal'
EXPLORER = 'https://astitva-estate.vercel.app/explore'
NPM = 'https://www.npmjs.com/package/astitva-solana-rwa-sdk'
DOWNLOADS = 'https://api.npmjs.org/downloads/point/2026-11-27:2026-12-19/astitva-solana-rwa-sdk'

MODULES = (
    ('Property evidence', 'The issuer records a fingerprint of each document and can add a new version when it changes. An authorized verifier signs a review record tied to that evidence, while the original files stay private.'),
    ('Placement records', 'An offering can record invitations, applications, allotments, and withdrawals against the same property. On-chain references do not contain investors’ names or personal files.'),
    ('Distribution receipts', 'The issuer commits a single summary fingerprint for a batch of receipts. An investor can check that their own receipt belongs to that batch without seeing the other receipts.'),
)

SDK = (
    ('Build transactions and read records', 'Typed helpers prepare registry instructions and fetch asset, document, offering, and distribution records. An authorized wallet signs any write.'),
    ('Fingerprint and version evidence', 'Hash a document locally so a verifier can compare the same bytes later. The SDK does not upload the file or decide whether it is authentic.'),
    ('Check a receipt offline', 'The /distribution entry point can verify whether a receipt is included in an expected batch commitment. That check does not need a wallet or a live Solana connection.'),
)

def cards(items):
    return ''.join(f'<div><dt>{escape(title)}</dt><dd>{escape(body)}</dd></div>' for title, body in items)

def showcase(breadcrumb, share):
    return f"""
<article class="cf-detail nv-case ast-case">
  {breadcrumb}
  <header class="nv-hero">
    <div class="nv-intro">
      <p class="nv-kicker">CASE STUDY <span>·</span> DEV3PACK GLOBAL HACKATHON</p>
      <h1>Astitva</h1>
      <p class="nv-lead">Make property records verifiable without putting private documents on-chain.</p>
      <p class="nv-summary">Astitva follows a fictional commercial property through document review, private-placement records, and distribution receipts. The Solana registry links those records to one asset. Astitva Estate is the web app, and the npm SDK lets other developers build on the same registry.</p>
      <div class="nv-actions">
        <a class="nv-primary" href="#astitva-sdk">Explore the SDK <span aria-hidden="true">↓</span></a>
        <a class="cf-action" href="{EXPLORER}">Open explorer <span aria-hidden="true">↗</span></a>
        <a class="cf-action" href="{SHOWCASE}">Dev3pack <span aria-hidden="true">↗</span></a>
        {share}
      </div>
    </div>
    <dl class="nv-meta">
      <div class="ast-cover"><dt class="cf-sr">Astitva artwork</dt><dd><img src="/assets/astitva-cover.webp" width="720" height="480" alt=""></dd></div>
      <div><dt>Event</dt><dd>Dev3pack Global Hackathon</dd></div>
      <div><dt>Package</dt><dd class="ast-downloads">1,000+ npm downloads</dd><dd class="nv-muted"><a href="{DOWNLOADS}">1,087 recorded Nov 27–Dec 19, 2026 ↗</a></dd></div>
      <div><dt>Stack</dt><dd class="nv-chips"><span>Solana</span><span>Anchor</span><span>Rust</span><span>TypeScript</span><span>Next.js</span><span>Supabase</span></dd></div>
    </dl>
  </header>
  <section class="nv-section" aria-labelledby="ast-modules">
    <div class="nv-heading"><p class="nv-kicker">01 / THE PROJECT</p><h2 id="ast-modules">Three records tied to one property</h2></div>
    <dl class="nv-stack">{cards(MODULES)}</dl>
  </section>
  <section class="nv-section" id="astitva-sdk" aria-labelledby="ast-sdk-title">
    <div class="nv-heading"><p class="nv-kicker">02 / PUBLISHED SDK</p><h2 id="ast-sdk-title">astitva-solana-rwa-sdk</h2></div>
    <p class="ast-intro">The TypeScript package handles the repetitive work of preparing Solana transactions, reading registry accounts, and checking receipt proofs. The published release is <strong>v0.1.3</strong>, under Apache-2.0.</p>
    <pre class="ast-install"><code>npm install astitva-solana-rwa-sdk</code></pre>
    <div class="nv-actions ast-sdk-links">
      <a class="nv-primary" href="{NPM}">View on npm <span aria-hidden="true">↗</span></a>
      <a class="cf-action" href="{SOURCE}/tree/main/sdk">SDK docs <span aria-hidden="true">↗</span></a>
      <a class="cf-action" href="{SOURCE}">Protocol on GitHub <span aria-hidden="true">↗</span></a>
    </div>
    <dl class="nv-stack">{cards(SDK)}</dl>
  </section>
  <section class="nv-section" aria-labelledby="ast-design">
    <div class="nv-heading"><p class="nv-kicker">03 / ARCHITECTURE</p><h2 id="ast-design">What stays private, and what goes on Solana</h2></div>
    <p class="ast-intro">A Next.js app uses Supabase for roles, reviews, and private uploads. A single Rust program built with Anchor records selected fingerprints and workflow events on Solana Devnet. Keeping the original files off-chain lets reviewers inspect the evidence without making those files public.</p>
    <figure class="ast-diagram"><a href="/assets/astitva-architecture.webp" aria-label="Open full-size Astitva architecture diagram"><img src="/assets/astitva-architecture.webp" width="1800" height="1126" loading="lazy" decoding="async" alt="Astitva architecture showing the app, TypeScript SDK, private evidence storage, and Solana registry modules."></a>
    <figcaption>Original <a href="{SOURCE}/blob/main/docs/architecture-detailed.png">protocol architecture ↗</a> · <a href="/assets/astitva-architecture.webp">View full size ↗</a></figcaption></figure>
  </section>
  <section class="nv-section nv-reading" aria-labelledby="ast-boundary">
    <div class="nv-heading"><p class="nv-kicker">04 / WHAT THE PROOF MEANS</p><h2 id="ast-boundary">A match is evidence of integrity, not legal proof</h2></div>
    <p>A matching document fingerprint means the bytes are unchanged. A valid receipt proof means the receipt was included in a recorded batch. Neither proves property ownership, that a document is genuine, or that rent or tax was paid.</p>
    <p class="nv-boundary"><strong>Experimental prototype.</strong> The explorer uses fictional data. Astitva is not a title registry, an investment offering, or a payment system.</p>
  </section>
  <nav class="cf-pager" aria-label="More projects"><a href="/works">← All works</a><a href="/works/nivasa">Next: NIVASA →</a></nav>
</article>"""
