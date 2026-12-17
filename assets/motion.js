/* Original, dependency-free motion for the portfolio. The native document, links and forms
   remain the source of truth; no route interception or scroll-jacking. */
(() => {
  'use strict';
  const $ = (s, root = document) => root.querySelector(s);
  const all = (s, root = document) => Array.from(root.querySelectorAll(s));
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const pointer = matchMedia('(hover: hover) and (pointer: fine)');
  const home = $('.homepage');
  const ease = 'cubic-bezier(.18,.83,.19,1)';
  const run = (el, frames, opts = {}) => {
    if (!el || reduced.matches || !el.animate) return null;
    return el.animate(frames, {duration:540, easing:ease, ...opts});
  };
  let intro = null;
  let introDelay = 0;
  let seen = false, internal = false;
  try {
    seen = sessionStorage.getItem('vg-intro-v5') === '1';
    internal = Number(sessionStorage.getItem('vg-route-at')||0) + 2500 > Date.now();
    sessionStorage.removeItem('vg-route-at');
  } catch {}
  document.addEventListener('click',e=>{
    const a=e.target.closest('a[href]'); if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button!==0 || a.target==='_blank') return;
    const url=new URL(a.href,location.href);
    if (url.origin===location.origin && url.pathname.replace(/\/$/,'')!==location.pathname.replace(/\/$/,'') && !url.hash) {
      try{ sessionStorage.setItem('vg-route-at',String(Date.now())); }catch{}
    }
  });
  const nav = performance.getEntriesByType?.('navigation')[0];
  if (((home && (!seen || nav?.type === 'reload')) || internal) && !reduced.matches && !document.hidden && !location.hash && nav?.type !== 'back_forward') {
    intro = document.createElement('div');
    intro.className = 'motion-intro'+(internal?' motion-intro-route':'');
    intro.setAttribute('aria-hidden', 'true');
    intro.innerHTML = '<svg viewBox="0 0 64 64" focusable="false"><path d="M32 2C36 22 42 28 62 32 42 36 36 42 32 62 28 42 22 36 2 32 22 28 28 22 32 2Z"/></svg><img src="/assets/mark.svg" alt="">';
    document.body.prepend(intro);
    if(home)try { sessionStorage.setItem('vg-intro-v5','1'); } catch {}
    introDelay = internal?330:930;
  }
  const dismiss = () => { intro?.remove(); intro=null; };
  if (intro) {
    setTimeout(dismiss, internal?405:1010);
    document.addEventListener('keydown', dismiss, {once:true});
    document.addEventListener('pointerdown', dismiss, {once:true,passive:true});
  }

  // A tiny circular wordmark turns around the existing, clickable home monogram.
  const brand = $('.brand');
  if (brand && $('.brand img')) {
    const ring = document.createElementNS('http://www.w3.org/2000/svg','svg');
    ring.setAttribute('viewBox','0 0 64 64');ring.setAttribute('aria-hidden','true');
    ring.setAttribute('focusable','false');ring.setAttribute('class','motion-wordmark');
    ring.innerHTML='<defs><path id="motion-name-circle" d="M32 32m-24 0a24 24 0 1 1 48 0a24 24 0 1 1 -48 0"/></defs><text><textPath href="#motion-name-circle" textLength="150">VEDANT GHARAT · ENGINEERING · </textPath></text>';
    brand.append(ring);
    if(!reduced.matches) run(ring,[{opacity:0,transform:'rotate(-95deg)'},{opacity:1,transform:'rotate(0deg)'}],{duration:920,delay:introDelay+20,fill:'backwards'});
  }

  // A small display-theatre detail on index routes: the central reading area stays clear.
  const route = location.pathname.replace(/\/+$/, '');
  if (!reduced.matches && ['/works','/articles'].includes(route) && !document.hidden && !location.hash && nav?.type !== 'back_forward') {
    const spill = document.createElement('div');
    spill.className = 'motion-petals'; spill.setAttribute('aria-hidden','true');
    const colors = ['#c1d4ba','#e7cf95','#bab7d9','#c4d7da','#dbaaa3'];
    for (let i=0; i<18; i++) {
      const p = document.createElement('i'), right = i % 2;
      const offset = 2+((i*13)%14);
      p.style.cssText = '--x:'+(right?100-offset:offset)+'%;--y:'+(9+((i*23)%31))+'%;--w:'+(4+(i%4))+'px;--dx:'+((right?-1:1)*(12+(i*17)%55))+'px;--rot:'+((right?-1:1)*(80+((i*77)%240)))+'deg;--color:'+colors[i%colors.length]+';--t:'+(900+(i*57)%300)+'ms;--delay:'+(80+(i*63)%440)+'ms';
      spill.append(p);
    }
    document.body.append(spill); setTimeout(()=>spill.remove(),2000);
  }

  // Spotlight: each card is a real link. Its controls are siblings, never buttons nested in a link.
  const spot = $('.hero .spot');
  if (spot) {
    const data = [
      ['NV','NIVASA','Real estate tokenization on Hedera','Document','Analyze','Verify','ETHGlobal Mumbai 2026','/works/nivasa'],
      ['OA','OpenAttend','Offline-first attendance with Spring Boot','Queue','Retry','Sync','Academic ERP','/works/openattend'],
      ['AB','AtomicBridge','Cross-border settlement with Hyperledger Fabric','Propose','Endorse','Settle','Syrus 7.0','/works/atomicbridge'],
      ['AW','Amaze on Work','Testing proposed incident fixes in isolated containers','Collect','Propose','Test','AWS Agents for Humans','https://github.com/iykyk-vedant/AWS-AFH']
    ];
    const wrap = document.createElement('div'); wrap.className='motion-spotlight';
    wrap.setAttribute('role','region');wrap.setAttribute('aria-label','Project spotlight');
    spot.replaceWith(wrap); wrap.append(spot);
    const shape = document.createElementNS('http://www.w3.org/2000/svg','svg');
    shape.setAttribute('viewBox','0 0 80 80'); shape.setAttribute('class','motion-scope'); shape.setAttribute('aria-hidden','true');shape.setAttribute('focusable','false');
    shape.innerHTML='<g fill="none" stroke="currentColor"><circle cx="40" cy="40" r="28" opacity=".25" stroke-dasharray="1 4"/><circle cx="40" cy="40" r="22" opacity=".3"/><path d="M9 40h10m42 0h10M40 9v10m0 42v10" opacity=".4"/><g class="motion-radar"><path d="M40 16a24 24 0 0 1 22 15" stroke-width="1.8"/><circle cx="64" cy="40" r="2" fill="currentColor" stroke="none"/></g><g class="motion-proof" stroke-width="1.2"><path class="motion-sigil"/></g></g>';
    const stages=[
      ['Document','Analyze','Verify','Review','Approve','Tokenize','Issue','Track'],
      ['Record','Queue','Reconnect','Retry','Identify','Check','Save','Sync'],
      ['Quote','Propose','Check','Endorse','Reserve','Settle','Reconcile','Record'],
      ['Collect','Inspect','Compare','Propose','Isolate','Test','Review','Summarize']
    ];
    const drawStage=()=>{
      const list=stages[index], start=Math.max(0,Math.min(step-1,list.length-3));
      cells.forEach((c,n)=>{
        const x=start+n;
        c.textContent=list[x];
        c.dataset.status=x===step?'current':x<step?'done':'queued';
      });
      wrap.dataset.step=String(step-start);
    };
    const sigils=['M31 32h17v17H31z M35 28h17v17 M35 40l3 3 7-7','M28 29h24v22H28z M28 35h24 M34 25v8 M46 25v8 M35 43l3 3 7-7','M27 40h26m-5-5 5 5-5 5m-16-10-5 5 5 5','M28 33h24v15H28z M31 37l3 3-3 3m7 0h7'];
    spot.prepend(shape);
    const controls = document.createElement('div');
    controls.className='motion-spot-ui';
    controls.innerHTML='<span aria-hidden="true" class="motion-sequence"></span><span class="motion-narration" role="status" aria-live="polite"></span>';
    const icon = paths => '<svg aria-hidden="true" viewBox="0 0 16 16"><path d="'+paths+'"/></svg>';
    const mkbutton = (id,label,paths) => {
      const b=document.createElement('button'); b.type='button'; b.dataset.spotAction=id;
      b.setAttribute('aria-label',label); b.title=label; b.innerHTML=icon(paths); controls.append(b); return b;
    };
    const prev=mkbutton('prev','Previous project','M10 3.5 5.5 8l4.5 4.5');
    const pause=mkbutton('pause','Pause automatic workflow steps','M5 3.5v9m6-9v9');
    const next=mkbutton('next','Next project','M6 3.5 10.5 8 6 12.5');
    wrap.append(controls);
    const title=$('.spot-head h2',spot), desc=$('.spot-head p',spot), mark=$('.mark',spot);
    const cells=all('.spot-coords span',spot), caption=$('.spot-label',spot), seq=$('.motion-sequence',controls), narr=$('.motion-narration',controls);
    let index=0, step=0, tick=0, paused=reduced.matches, hovering=false, focused=false, onscreen=true;
    let timer=0, resumeHere=false;
    const draw = (manual=false,initial=false) => {
      const d=data[index]; wrap.dataset.slide=String(index); wrap.dataset.step=String(step);
      title.textContent=d[1]; desc.textContent=d[2]; mark.textContent=d[0];
      mark.classList.toggle('spot-nivasa-logo', d[7] === '/works/nivasa');
      spot.setAttribute('href',d[7]);
      spot.setAttribute('aria-label','Explore '+d[1]+': '+d[2]);
      drawStage();
      caption.textContent='Project spotlight · '+d[6];
      seq.textContent=String(index+1).padStart(2,'0')+' / '+String(data.length).padStart(2,'0');
      $('.motion-sigil',shape).setAttribute('d',sigils[index]);
      if (!initial) {
        [$('.spot-head',spot),$('.spot-coords',spot),caption].forEach((el,n)=>run(el,[{opacity:.1,transform:'translateX(13px)'},{opacity:1,transform:'translateX(0)'}],{duration:420,delay:n*42,fill:'backwards'}));
      }
      if (manual) narr.textContent='Showing '+d[1]+', project '+(index+1)+' of '+data.length+'.';
    };
    const canPlay=()=>!paused&&!reduced.matches&&!document.hidden&&onscreen&&(resumeHere||(!hovering&&!focused));
    const schedule = () => {
      clearInterval(timer); wrap.dataset.playing=String(canPlay());
      pause.hidden=reduced.matches;
      const label=paused?'Play automatic workflow steps':'Pause automatic workflow steps';
      if (pause.getAttribute('aria-label')!==label) {
        pause.setAttribute('aria-label',label); pause.title=label;
        pause.innerHTML=icon(paused?'M5 3l7 5-7 5z':'M5 3.5v9m6-9v9');
      }
      if (!canPlay()) return;
      timer=setInterval(()=>{
        if (!canPlay()) return;
        tick++; step=tick%stages[index].length; drawStage();
        if (step===0) {run($('.motion-scope',spot),[{opacity:.45},{opacity:1}],{duration:900});}
      },2200);
    };
    const manual=delta=>{index=(index+delta+data.length)%data.length;step=tick=0;paused=true;resumeHere=false;draw(true);schedule();};
    prev.addEventListener('click',()=>manual(-1));next.addEventListener('click',()=>manual(1));
    pause.addEventListener('click',()=>{paused=!paused;resumeHere=!paused;schedule();});
    wrap.addEventListener('focusin',()=>{focused=true;resumeHere=false;schedule();});
    wrap.addEventListener('focusout',e=>{focused=wrap.contains(e.relatedTarget);schedule();});
    wrap.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse'){hovering=true;resumeHere=false;schedule();}});
    wrap.addEventListener('pointerleave',()=>{hovering=false;schedule();});
    document.addEventListener('visibilitychange',schedule);
    window.addEventListener('pagehide',()=>clearInterval(timer));
    window.addEventListener('pageshow',schedule);
    reduced.addEventListener?.('change',()=>{if(reduced.matches) paused=true;schedule();});
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(entries=>{onscreen=entries[0].isIntersecting;schedule();}).observe(wrap);
    }
    draw(false,true);schedule();
  }

  // Element-level entrances. No link interception; normal navigation, scroll restoration, text
  // selection, find-in-page, and focus still work even while an entrance is in flight.
  const sel = ['.topbar','.status-wrap','.bio','.motion-spotlight','.duo>.linkcard','.social>.pill','.home-social .social-icon-pill',
    '.homepage section:not(.hero)>.card','.pagehead','.filters','.skillstrip','.service-strip','.service-index',
    '.page-content .grid>.card','.reading>.eyebrow','.reading>h1','.reading>.byline','.reading>.case-art','.reading>p:not(.eyebrow,.byline)',
    '.page-content>.guestbook','.support-home>h2','.support-grid>.card','.support-cta','.cf-heading','.cf-tabs','.cf-decor','.cf-item','.cf-detail > *','[data-fidelity-reveal]','.footer'];
  const allTargets=all(sel.join(','));
  const allTargetSet=new Set(allTargets);
  // A card moving inside a moving wrapper would compound the scale; reveal the outer slot once.
  const targets=allTargets.filter(el=>{
    for(let p=el.parentElement;p&&p!==document.body;p=p.parentElement) if(allTargetSet.has(p)) return false;
    return true;
  });
  const anims=new Map();
  const waiting=new Set();
  const focusReady=el=>{
    if (!el) return;
    for (let p=el; p&&p!==document.documentElement; p=p.parentElement) {
      if (p.hasAttribute('data-motion-reveal')) {
        p.dataset.motionState='in'; waiting.delete(p); anims.get(p)?.cancel();
      }
    }
  };
  document.addEventListener('focusin',e=>focusReady(e.target));
  const watchAllowed = !reduced.matches && !!Element.prototype.animate && 'IntersectionObserver' in window && !location.hash && nav?.type!=='back_forward';
  if (watchAllowed) {
    const title=$('.bio-main h1') || $('.pagehead h1') || $('.reading>h1');
    if (title && !title.children.length) {
      const name=title.textContent; const words=name.split(/(\s+)/);
      const clipped=document.createElement('span');clipped.className='motion-narration';clipped.textContent=name;
      const visual=document.createElement('span');visual.setAttribute('aria-hidden','true');
      for(const word of words){
        if (/^\s+$/.test(word)) {visual.append(document.createTextNode(' '));continue;}
        const box=document.createElement('span');box.className='motion-title-word';
        for(const char of Array.from(word)){const g=document.createElement('span');g.className='motion-glyph';g.textContent=char;box.append(g);}
        visual.append(box);
      }
      title.replaceChildren(clipped,visual);
    }
    const reveal=(el,delay=0)=>{
      if (!waiting.delete(el)) return;
      el.dataset.motionState='in';
      const soften=el.matches('.topbar,.cf-heading,.cf-tabs,.cf-decor,.filters,.status-wrap,.byline,.eyebrow');
      const y=el.matches('.cf-heading,.cf-tabs,.cf-decor')?100:27;
      const frames=soften?[{opacity:0,transform:'translateY('+y+'px)'},{opacity:1,transform:'translateY(0)'}]:
        [{opacity:0,transform:'scale(.6)'},{opacity:1,transform:'scale(1)'}];
      const effect=run(el,frames,{duration:1500,easing:'ease',delay,fill:'backwards'});
      if(effect){anims.set(el,effect);effect.onfinish=()=>anims.delete(el);}
      if(title && (el===title||el.contains(title))){
        all('.motion-glyph',title).forEach((g,i)=>run(g,[{opacity:0,transform:'translateY(.55em) rotate(5deg)'},{opacity:1,transform:'translateY(0) rotate(0deg)'}],{duration:920,delay:delay+65+Math.min(i,38)*23,fill:'backwards'}));
      }
    };
    const observer = new IntersectionObserver(entries=>{
      for (const entry of entries.filter(e=>e.isIntersecting).sort((a,b)=>a.boundingClientRect.top-b.boundingClientRect.top || a.boundingClientRect.left-b.boundingClientRect.left)) {
        observer.unobserve(entry.target); reveal(entry.target);
      }
    },{threshold:.065,rootMargin:'0px 0px -12px 0px'});
    const rects=targets.map(el=>el.getBoundingClientRect());
    targets.forEach((el,i)=>{
      el.dataset.motionReveal=''; el.dataset.motionState='waiting'; waiting.add(el);
      const box=rects[i];
      if (box.top < innerHeight && box.bottom>0 && box.height>0) {
        const delay=el.matches('.topbar')?0:introDelay;
        reveal(el,delay);
      } else observer.observe(el);
    });
    const settle=()=>{observer.disconnect(); waiting.forEach(el=>el.dataset.motionState='in');waiting.clear();anims.forEach(a=>a.cancel());anims.clear();dismiss();};
    reduced.addEventListener?.('change',()=>{if(reduced.matches) {settle();all('.motion-glyph').forEach(g=>g.getAnimations().forEach(a=>a.cancel()));$('.motion-petals')?.remove();}});
    window.addEventListener('pageshow',e=>{if(e.persisted)settle();});
    window.addEventListener('beforeprint',settle);
    // Filtered cards are toggled by site.js before this listener is called.
    $('.filters')?.addEventListener('click',e=>{
      if(!e.target.closest('button[data-filter]'))return;
      all('.filtered [data-group]:not([hidden])').forEach((el,i)=>{
        observer.unobserve(el);waiting.delete(el);el.dataset.motionState='in';anims.get(el)?.cancel();
        const a=run(el,[{opacity:0,transform:'scale(.6)'},{opacity:1,transform:'scale(1)'}],{duration:1500,easing:'ease',fill:'backwards'});
        if(a)anims.set(el,a);
      });
    });
  }
  if (pointer.matches && !reduced.matches) {
    all('.card:not(.service-index)').forEach(card=>{
      card.dataset.motionLight=''; let raf=0,x=0,y=0;
      card.addEventListener('pointermove',event=>{
        if (event.pointerType!=='mouse'||reduced.matches) return; x=event.clientX; y=event.clientY;
        if (!raf) raf=requestAnimationFrame(()=>{raf=0;const r=card.getBoundingClientRect();card.style.setProperty('--motion-x',(x-r.left)+'px');card.style.setProperty('--motion-y',(y-r.top)+'px');});
      },{passive:true});
    });
  }
})();
