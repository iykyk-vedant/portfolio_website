from contact_links import GERRIT, SOCIAL_LINKS, render_contact_links, social_icon

HOME = ('Home', '''
<div class="status-wrap"><a class="status view-badge" href="/visitors"><span aria-hidden="true">◉</span> Visitor page <span aria-hidden="true">↗</span></a></div>
<section class="grid hero" aria-label="Introduction and featured work">
  <article class="card bio">
    <div class="bio-main">
      <a href="/about" class="portrait-link" aria-label="About Vedant"><img src="/assets/profile-illustration.svg" width="136" height="136" alt=""></a>
      <div><div class="eyebrow role-slot"><span class="motion-narration">Software engineer</span><span aria-hidden="true" data-role-cycle>SOFTWARE ENGINEER.</span></div>
        <h1>Vedant Gharat</h1><p>I’m a third-year IT student at VESIT, Mumbai. I build full-stack apps with Java, React and PostgreSQL and contribute to open source.</p></div>
    </div>
    <div class="inset lab-slot">
      <header><span class="mark" aria-hidden="true">VG</span><div><h2>Build Lab <span class="slot-caption">Project space</span></h2>
      <div class="lab-links"><a class="tag" href="/works">Visit work</a><a class="tag" href="https://github.com/iykyk-vedant" aria-label="GitHub">GH</a><a class="tag" href="https://gerrit.wikimedia.org/r/dashboard/iyiyk-vedant">Gerrit</a><a class="tag" href="https://www.mediawiki.org/w/index.php?title=User:Iyiyk-vedant">MediaWiki</a></div></div></header>
      <p>At Electrolyte Solutions, I cut repair tag entry time by 75%, from 160 to 40 seconds.</p>
      <div class="badges lab-products"><span>Recent projects:</span><a class="tag" href="/works/nivasa">NIVASA</a><a class="tag" href="/works/openattend">OpenAttend</a><a class="tag" href="/works/electrolyte-repair-tracker">Repair Tracker</a></div>
    </div>
  </article>
  <div class="hero-right">
    <a href="/works/nivasa" class="card spot linkcard"><div class="spot-head"><span class="mark" aria-hidden="true">NV</span><div><h2>NIVASA</h2><p>Real estate tokenization on Hedera</p></div></div><div class="spot-coords"><span>Document</span><span>Analyze</span><span>Verify</span></div><p class="spot-label">Project spotlight · ETHGlobal Mumbai 2026</p></a>
    <div class="duo"><a href="/about" class="card linkcard"><span class="cardstamp" aria-hidden="true">My Story</span><span class="eyebrow">Background</span><h2>About me</h2><span class="slot-arrow" aria-hidden="true">↗</span></a><a href="/works" class="card linkcard"><span class="cardstamp" aria-hidden="true">My Work</span><span class="eyebrow">Selected projects</span><h2>What I’ve built</h2><span class="slot-arrow" aria-hidden="true">↗</span></a></div>
  </div>
</section>
<nav class="social home-social" aria-label="Social profiles">
  <div class="social-side social-side-left">''' + render_contact_links((SOCIAL_LINKS[3], SOCIAL_LINKS[5], SOCIAL_LINKS[4]), "social-icon-pill", icons=True) + '''</div>
  <a href="''' + SOCIAL_LINKS[2][1] + '''" class="social-profile pill" aria-label="Connect with Vedant Gharat on X">
    <img class="social-profile-avatar" src="/assets/profile-illustration.svg" width="40" height="40" alt="">
    <span class="social-profile-name"><strong>Vedant Gharat</strong><small>@VedantGharat13</small></span>
    <span class="social-profile-cta">Connect on ''' + social_icon("X") + '''</span>
  </a>
  <div class="social-side social-side-right">''' + render_contact_links((SOCIAL_LINKS[1], SOCIAL_LINKS[0], ("Gerrit", GERRIT)), "social-icon-pill", icons=True) + '''</div>
</nav>
<section class="grid primary-tiles" aria-label="Explore the portfolio">
  <a href="/service" class="card linkcard feature service"><span class="eyebrow">Frontend · APIs · Deployment</span><h2>Explore my services</h2><span class="slot-arrow" aria-hidden="true">↗</span></a>
  <a href="/articles" class="card linkcard feature writing"><span class="eyebrow">Engineering notes and ideas</span><h2>Explore my articles</h2><span class="slot-arrow" aria-hidden="true">↗</span></a>
</section>
<section class="grid more second-tiles" aria-label="Collection and contact">
  <a href="/collection" class="card linkcard feature collection-art"><span class="eyebrow">A shelf of useful things</span><h2>Collection worth exploring</h2><span class="slot-arrow" aria-hidden="true">↗</span></a>
  <a href="/contact" class="card linkcard feature contact-art"><span class="eyebrow">Internships · Open source</span><h2>Let’s work together</h2><span class="slot-arrow" aria-hidden="true">↗</span></a>
</section>
<section class="support-home" aria-labelledby="support-title">
  <h2 id="support-title" class="eyebrow">Sponsors</h2>
  <div class="grid support-grid">
    <article class="card support-demo"><span class="slot-badge">Placeholder</span><header><span class="mark" aria-hidden="true">ST</span><div><h3>Studio Tern</h3><p>Example partner slot</p></div></header><div class="keywords" aria-hidden="true"><div><span>Product design · Prototyping · Engineering · Documentation · </span><span>Product design · Prototyping · Engineering · Documentation · </span></div></div></article>
    <article class="card support-demo"><span class="slot-badge">Placeholder</span><header><span class="mark" aria-hidden="true">CC</span><div><h3>Cirrus Collective</h3><p>Example partner slot</p></div></header><div class="keywords" aria-hidden="true"><div><span>Developer tools · Open source · Systems · Collaboration · </span><span>Developer tools · Open source · Systems · Collaboration · </span></div></div></article>
  </div>
  <div class="card support-cta"><div><span class="eyebrow">Collaboration slot</span><h2>Want to be here?</h2><p>Let’s talk about what you’re building.</p></div><label class="slide-cta"><span data-slide-label>Slide to contact</span><input type="range" min="0" max="100" value="0" aria-label="Slide to open the contact page" data-slide-contact></label><a class="pill slide-fallback" href="/contact">Open contact page</a></div>
</section>
''')
