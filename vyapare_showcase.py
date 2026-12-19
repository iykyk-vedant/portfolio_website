"""VyaparE case study, based on the team's SIH 2026 idea deck."""
from html import escape

DEMO = "https://docs.google.com/videos/d/1HDjiRq2QJcfUu99wQXnT5kerHHJqdLZsS7nbS89Q_g4/play"

WORKFLOW = (
    ('Enter three details', 'Start with a district, block, or village, the business idea, and the amount of money available upfront.'),
    ('Check the local market', 'Use local data to estimate demand, show nearby competition, and flag things worth checking, such as seasonality or supply costs.'),
    ('Compare costs and repayments', 'Adjust estimated expenses and see how the budget, borrowing requirement, and monthly repayment estimate change.'),
    ('Explore possible schemes', 'Use the project profile to surface government schemes worth checking. The prototype does not determine official eligibility.'),
)

STACK = (
    ('Flutter', 'The proposed app interface asks one question at a time and presents the results in plain language.'),
    ('Node.js & Express', 'The backend design ties together business profiles, location lookups, and budget estimates.'),
    ('PostgreSQL, PostGIS & Supabase', 'PostgreSQL stores the records; PostGIS supports nearby-area and distance queries; Supabase is listed for storage.'),
    ('Python, pandas & NumPy', 'Clean and combine datasets that were published at different times and at different geographic levels.'),
    ('Pipecat & Sarvam AI', 'The proposed voice layer is for regional-language input and read-aloud support. It is separate from the repayment calculations.'),
)

DATA = (
    ('Census 2011', 'Population, households, and workforce. A baseline, not a current customer count.'),
    ('Udyam MSME registry', 'A starting point for local business density. It does not capture every informal shop.'),
    ('MoSPI household spending survey', 'Spending patterns from HCES 2023–24. Survey-level context, not transactions in a specific village.'),
    ('Agmarknet & OpenStreetMap', 'Mandi prices and arrivals for selected commodities, plus map data for roads and places.'),
)

def grid(items):
    return ''.join(f'<div><dt>{escape(title)}</dt><dd>{escape(body)}</dd></div>' for title, body in items)

def showcase(breadcrumb, share):
    steps = ''.join(
        f'<li><span aria-hidden="true">0{i}</span><div><h3>{escape(title)}</h3><p>{escape(text)}</p></div></li>'
        for i, (title, text) in enumerate(WORKFLOW, 1)
    )
    return f"""
<article class="cf-detail nv-case vy-case">
  {breadcrumb}
  <header class="nv-hero">
    <div class="nv-intro">
      <p class="nv-kicker">CASE STUDY <span>·</span> SMART INDIA HACKATHON 2026</p>
      <h1>VyaparE</h1>
      <p class="nv-lead">Before you borrow, know your business.</p>
      <p class="nv-summary">VyaparE is a prototype for first-time entrepreneurs in rural and semi-urban India. It connects two questions people often have to answer separately: Is there room for my business here, and can I afford to start it?</p>
      <div class="nv-actions">
        <a class="nv-primary" href="#vyapare-demo">Watch demo <span aria-hidden="true">↓</span></a>
        <a class="cf-action" href="#vyapare-flow">Workflow <span aria-hidden="true">↓</span></a>
        <a class="cf-action" href="#vyapare-data">Explore the data <span aria-hidden="true">↓</span></a>
        {share}
      </div>
    </div>
    <dl class="nv-meta">
      <div><dt>Event</dt><dd>Smart India Hackathon 2026</dd></div>
      <div><dt>Team</dt><dd>Local Claude</dd></div>
      <div><dt>Problem statement</dt><dd>SIH26091 · Business advisory and financial planning for rural micro-entrepreneurs</dd></div>
      <div><dt>Status</dt><dd>Hackathon prototype</dd></div>
      <div><dt>Architecture</dt><dd class="nv-chips"><span>Flutter</span><span>Express</span><span>PostGIS</span><span>Python</span><span>Supabase</span></dd></div>
    </dl>
  </header>
  <section class="nv-section" id="vyapare-demo" aria-labelledby="vy-demo-heading">
    <div class="nv-heading"><p class="nv-kicker">01 / DEMO</p><h2 id="vy-demo-heading">See the original VyaparE prototype</h2></div>
    <a class="vy-video-link" href="{DEMO}">
      <span class="vy-play" aria-hidden="true">▶</span>
      <span>Watch the SIH demo <small>Opens in Google Vids ↗</small></span>
    </a>
    <p class="nv-film-note">Original demo linked in the team's SIH 2026 submission.</p>
    <div class="nv-gallery vy-gallery" aria-label="Screenshots from the original VyaparE demo">
      <figure>
        <a href="/assets/vyapare-demo-language.webp" aria-label="Open the language selection screenshot">
          <img src="/assets/vyapare-demo-language.webp" width="340" height="644" loading="lazy" decoding="async" alt="VyaparE language selection screen with Marathi selected.">
        </a>
        <figcaption><strong>Pick a language</strong><span>The prototype shows its regional-language options, with Marathi selected in the demo.</span></figcaption>
      </figure>
      <figure>
        <a href="/assets/vyapare-demo-capital.webp" aria-label="Open the available capital screenshot">
          <img src="/assets/vyapare-demo-capital.webp" width="340" height="644" loading="lazy" decoding="async" alt="Marathi form for entering available startup capital using presets or a keypad.">
        </a>
        <figcaption><strong>Set the starting budget</strong><span>Enter available capital with a preset or the numeric keypad.</span></figcaption>
      </figure>
      <figure>
        <a href="/assets/vyapare-demo-results.webp" aria-label="Open the feasibility results screenshot">
          <img src="/assets/vyapare-demo-results.webp" width="340" height="644" loading="lazy" decoding="async" alt="Prototype feasibility results for a dairy business in Alibag with an adjustable capital slider.">
        </a>
        <figcaption><strong>Compare the results</strong><span>The demo shows a feasibility score and an adjustable budget. The figures are examples, not lending advice.</span></figcaption>
      </figure>
    </div>
  </section>
  <section class="nv-section" aria-labelledby="vy-example">
    <div class="nv-heading"><p class="nv-kicker">02 / EXAMPLE</p><h2 id="vy-example">Could a new flour mill work here?</h2></div>
    <div class="vy-scene">
      <div class="vy-example-copy">
        <p class="nv-kicker">ILLUSTRATIVE SCENARIO</p>
        <p>Someone considering a flour mill can compare nearby mills, check local demand signals, and adjust assumptions such as rent and equipment costs before taking on a loan.</p>
        <ul class="vy-signals"><li>Nearby competition</li><li>Startup costs</li><li>Estimated monthly repayment</li></ul>
      </div>
      <div class="vy-map" aria-hidden="true">
        <svg viewBox="0 0 480 264" fill="none" xmlns="http://www.w3.org/2000/svg">
          <defs><pattern id="vy-grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0v24" stroke="#527965" stroke-opacity=".22"/></pattern></defs>
          <rect width="480" height="264" fill="url(#vy-grid)"/>
          <path d="M0 198C96 182 95 81 194 99S323 181 480 61M0 64C76 37 132 39 212 90S348 210 480 191M80 0C73 96 135 146 135 264M366 0C358 105 400 160 426 264" stroke="#82b196" stroke-opacity=".35" stroke-width="1.8"/>
          <circle cx="250" cy="128" r="94" stroke="#98dcb1" stroke-opacity=".46" stroke-dasharray="4 6"/><circle cx="250" cy="128" r="65" fill="#98dcb1" fill-opacity=".08" stroke="#98dcb1" stroke-opacity=".6"/>
          <path d="M250 148s-17-19-17-30a17 17 0 0 1 34 0c0 11-17 30-17 30Z" fill="#a8edbb"/><circle cx="250" cy="118" r="6" fill="#142a22"/>
          <g fill="#e9c891"><circle cx="178" cy="111" r="5"/><circle cx="286" cy="67" r="5"/><circle cx="311" cy="167" r="5"/><circle cx="199" cy="179" r="5"/></g>
        </svg>
      </div>
    </div>
  </section>
  <section class="nv-section nv-reading" aria-labelledby="vy-problem">
    <div class="nv-heading"><p class="nv-kicker">03 / THE PROBLEM</p><h2 id="vy-problem">A general business plan misses what’s nearby</h2></div>
    <p>Two villages can have different competitors, market access, and costs even if they're in the same district. VyaparE starts with the user's location and puts the local picture alongside the budget, so the entrepreneur can see what to confirm before committing money.</p>
  </section>
  <section class="nv-section" id="vyapare-flow" aria-labelledby="vy-flow">
    <div class="nv-heading"><p class="nv-kicker">04 / THE WORKFLOW</p><h2 id="vy-flow">From business idea to a plan you can compare</h2></div>
    <ol class="nv-steps">{steps}</ol>
  </section>
  <section class="nv-section" id="vyapare-data" aria-labelledby="vy-data">
    <div class="nv-heading"><p class="nv-kicker">05 / DATA SOURCES</p><h2 id="vy-data">What goes into the local assessment</h2></div>
    <dl class="nv-stack">{grid(DATA)}</dl>
  </section>
  <section class="nv-section" aria-labelledby="vy-tech">
    <div class="nv-heading"><p class="nv-kicker">06 / TECHNICAL APPROACH</p><h2 id="vy-tech">What each technology does</h2></div>
    <dl class="nv-stack">{grid(STACK)}</dl>
    <figure class="vy-architecture">
      <a href="/assets/vyapare-sih-architecture.webp" aria-label="Open full-size SIH architecture diagram">
        <img src="/assets/vyapare-sih-architecture.webp" width="1190" height="1070" loading="lazy" decoding="async" alt="SIH architecture diagram: local data and user inputs flow into feasibility scoring, a rules-based repayment calculator, and a separate explanation layer.">
      </a>
      <figcaption>Architecture diagram from our SIH 2026 presentation. The score and loan figures are examples, not verified outcomes. <a href="/assets/vyapare-sih-architecture.webp">View full size ↗</a></figcaption>
    </figure>
  </section>
  <section class="nv-section nv-reading" aria-labelledby="vy-takeaway">
    <div class="nv-heading"><p class="nv-kicker">07 / ENGINEERING TAKEAWAY</p><h2 id="vy-takeaway">Keep the forecast separate from the math</h2></div>
    <p>Market signals are estimates, but repayment math should be reproducible from the same inputs. The design uses a rules-based calculator for costs and repayments. Learning how to weight the market signals with XGBoost or LightGBM was future work in the submission.</p>
    <p class="nv-boundary"><strong>Planning tool, not a lender.</strong> Estimates don’t promise demand, profitability, loan approval, or official scheme eligibility.</p>
  </section>
  <nav class="cf-pager" aria-label="More projects"><a href="/works">← All works</a><a href="/works/electrolyte-repair-tracker">Next: Repair Tracker →</a></nav>
</article>"""
