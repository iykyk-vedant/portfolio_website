"""Amaze on Work case study, with the shared project showcase layout."""
from html import escape

DEVPOST = 'https://devpost.com/software/local_claude_agent'
SOURCE = 'https://github.com/iykyk-vedant/AWS-AFH'
EVENT = 'https://agentsforhumans.devpost.com/'
VIDEO = 'https://www.youtube.com/watch?v=BBTWefy4btk'
EMBED = 'https://www.youtube-nocookie.com/embed/BBTWefy4btk'

STEPS = (
    ('Read the alert', 'Pull the error, stack trace, and affected files out of an incident report so a reviewer can see what failed.'),
    ('Trace the affected code', 'Follow which functions call each other to identify likely causes and see what else the proposed change could touch.'),
    ('Propose and test a small fix', 'Draft and review a patch, then run the existing tests before and after it in a disposable Docker container.'),
    ('Hand it to an engineer', 'Package the proposed change, test results, and risk assessment for review. Higher-risk cases are escalated rather than applied.'),
)

STACK = (
    ('Strands Agents SDK', 'Coordinates the steps from parsing the alert to analyzing the code, testing a patch, and deciding how to hand it off.'),
    ('Amazon Bedrock & AgentCore', 'Bedrock provides the models that interpret context and propose changes. AgentCore is the runtime integration for the workflow.'),
    ('Neo4j & NetworkX', 'Represent functions, imports, and calls as a graph. That gives the agent a map of the relevant code instead of a pile of files.'),
    ('Docker', 'Runs the original and patched code in disposable test environments so their results can be compared.'),
    ('Python & FastAPI', 'Power the agent and its API. MCP integrations connect the workflow to tools such as GitHub, Slack, and Jira.'),
)

def showcase(breadcrumb, share):
    steps = ''.join(
        f'<li><span aria-hidden="true">0{i}</span><div><h3>{escape(title)}</h3><p>{escape(body)}</p></div></li>'
        for i, (title, body) in enumerate(STEPS, 1)
    )
    stack = ''.join(f'<div><dt>{escape(title)}</dt><dd>{escape(body)}</dd></div>' for title, body in STACK)
    return f"""
<article class="cf-detail nv-case amaze-case">
  {breadcrumb}
  <header class="nv-hero">
    <div class="nv-intro">
      <p class="nv-kicker">CASE STUDY <span>·</span> AWS AGENTS FOR HUMANS</p>
      <h1>Amaze on Work</h1>
      <p class="nv-lead">Turn a noisy incident alert into a fix an engineer can review.</p>
      <p class="nv-summary">We built a prototype that reads an alert, traces the affected code, and tests a proposed fix in Docker. The engineer gets the patch and the test results together, rather than just an AI suggestion.</p>
      <div class="nv-actions">
        <a class="nv-primary" href="#amaze-demo">Watch demo <span aria-hidden="true">↓</span></a>
        <a class="cf-action" href="{DEVPOST}">Devpost <span aria-hidden="true">↗</span></a>
        <a class="cf-action" href="{SOURCE}">GitHub <span aria-hidden="true">↗</span></a>
        {share}
      </div>
    </div>
    <dl class="nv-meta">
      <div class="amaze-cover"><dt class="cf-sr">Project cover</dt><dd><img src="/assets/amaze-on-work-cover.webp" width="333" height="222" alt=""></dd></div>
      <div><dt>Event</dt><dd><a href="{EVENT}">AWS Agents for Humans ↗</a></dd></div>
      <div><dt>Track</dt><dd>Professional Agents</dd></div>
      <div><dt>Team</dt><dd>Vedant Gharat, RiShBhs-Code Gupta, Prasad Mahajan</dd></div>
      <div><dt>Stack</dt><dd class="nv-chips"><span>Python</span><span>Strands</span><span>Bedrock AgentCore</span><span>Neo4j</span><span>Docker</span><span>MCP</span></dd></div>
    </dl>
  </header>
  <section class="nv-section" id="amaze-demo" aria-labelledby="amaze-demo-heading">
    <div class="nv-heading"><p class="nv-kicker">01 / DEMO</p><h2 id="amaze-demo-heading">See the incident-to-fix workflow</h2></div>
    <iframe class="nv-film" src="{EMBED}" title="Amaze on Work hackathon demo" width="1280" height="720" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>
    <p class="nv-film-note">The original submission walkthrough. <a href="{VIDEO}">Watch on YouTube ↗</a> · <a href="{DEVPOST}">View on Devpost ↗</a></p>
  </section>
  <section class="nv-section nv-reading" aria-labelledby="amaze-problem-heading">
    <div class="nv-heading"><p class="nv-kicker">02 / THE PROBLEM</p><h2 id="amaze-problem-heading">The alert tells you what broke, not where to start</h2></div>
    <p>When a service fails, the useful clues are often spread across logs, source code, and issue trackers. The agent brings those clues together, narrows down the code involved, and prepares a candidate fix with evidence a reviewer can inspect.</p>
  </section>
  <section class="nv-section" aria-labelledby="amaze-flow-heading">
    <div class="nv-heading"><p class="nv-kicker">03 / THE WORKFLOW</p><h2 id="amaze-flow-heading">From alert to reviewable patch</h2></div>
    <ol class="nv-steps">{steps}</ol>
  </section>
  <section class="nv-section" aria-labelledby="amaze-stack-heading">
    <div class="nv-heading"><p class="nv-kicker">04 / BUILT WITH</p><h2 id="amaze-stack-heading">What each technology does</h2></div>
    <dl class="nv-stack">{stack}</dl>
  </section>
  <section class="nv-section nv-reading" aria-labelledby="amaze-takeaway-heading">
    <div class="nv-heading"><p class="nv-kicker">05 / ENGINEERING TAKEAWAY</p><h2 id="amaze-takeaway-heading">Test the patch, not the model’s confidence</h2></div>
    <p>A passing run is more useful when there’s a baseline to compare it with. Reviewers can see which tests changed and which parts of the code the patch might affect. Passing the available tests is evidence, not a guarantee against every regression.</p>
  </section>
  <nav class="cf-pager" aria-label="More projects"><a href="/works">← All works</a><a href="/works/vyapare">Next: VyaparE →</a></nav>
</article>"""
