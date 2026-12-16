(() => {
  'use strict';
  const root = document.querySelector('[data-cf-catalog]');
  const reduce = window.matchMedia('(prefers-reduced-motion:reduce)');
  const signal = (node,text) => {
    const s=(node.closest('[data-cf-catalog],.cf-detail') || document).querySelector('[data-cf-status]');
    if(s) s.textContent=text;
  };
  const animate = node => {
    if(reduce.matches || !node.animate) return;
    (node._cfMotion || []).forEach(a=>a.cancel());
    node._cfMotion=[node.animate([{opacity:0,transform:'scale(.6)'},{opacity:1,transform:'scale(1)'}],{duration:1500,easing:'ease'})];
  };
  if(root){
    const buttons=[...root.querySelectorAll('[data-cf-filter]')], cards=[...root.querySelectorAll('[data-cf-groups]')], panels=[...root.querySelectorAll('[data-cf-panel]')];
    let current='0';
    function select(n){
      if(n===current) return;
      current=n;
      buttons.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.cfFilter===n)));
      let count=0;
      for(const c of cards){
        c.hidden=!c.dataset.cfGroups.split(' ').includes(n);
        if(!c.hidden){count++;animate(c);}
      }
      for(const p of panels){
        p.hidden=p.dataset.cfPanel!==n;
        if(!p.hidden){const items=[...p.querySelectorAll('.cf-item')];count+=items.length;items.filter(el=>el.getBoundingClientRect().top<innerHeight+120).forEach(animate);}
      }
      const empty=root.querySelector('.cf-empty');if(empty)empty.hidden=count!==0;
      signal(root,count+(count===1?' item':' items')+' shown');
    }
    buttons.forEach((b,i)=>{
      b.addEventListener('click',()=>select(b.dataset.cfFilter));
      b.addEventListener('keydown',e=>{
        if(!['ArrowLeft','ArrowRight','Home','End'].includes(e.key))return;
        e.preventDefault();
        const next=e.key==='Home'?0:e.key==='End'?buttons.length-1:(i+(e.key==='ArrowRight'?1:-1)+buttons.length)%buttons.length;
        buttons[next].focus();select(buttons[next].dataset.cfFilter);
      });
    });
    function anchor(){if(!/^#perspective-\d+$/.test(location.hash))return;const el=document.getElementById(location.hash.slice(1));if(el){select('1');requestAnimationFrame(()=>el.scrollIntoView({block:'center',behavior:'instant'}));}}
    anchor();window.addEventListener('hashchange',anchor);
  }
  async function share(button,url,text){
    let native=false;
    try {
      if(typeof navigator.share==='function'){native=true;await navigator.share({title:document.title,url,text});return;}
      if(!navigator.clipboard) throw new Error('unavailable');
      await navigator.clipboard.writeText(url);
      signal(button,'Link copied.');
      const old=button.innerHTML;button.textContent=button.hasAttribute('data-cf-share')?'Link copied':'✓';
      setTimeout(()=>button.innerHTML=old,1400);
    } catch(err){
      if(native && err.name==='AbortError') return;
      const fallback=document.createElement('dialog');fallback.className='cf-share-dialog';
      const label=document.createElement('label');label.textContent='Copy this link';
      const field=document.createElement('input');field.value=url;field.readOnly=true;label.append(field);
      const close=document.createElement('button');close.type='button';close.className='cf-action';close.textContent='Done';close.onclick=()=>fallback.close();
      fallback.append(label,close);document.body.append(fallback);fallback.addEventListener('close',()=>fallback.remove(),{once:true});fallback.showModal();field.select();
    }
  }
  function download(card){
    const wordLines=[''];
    card.querySelector('p').textContent.split(/\s+/).forEach(w=>{const i=wordLines.length-1;if((wordLines[i]+' '+w).trim().length>48 && wordLines[i])wordLines.push(w);else wordLines[i]=(wordLines[i]+' '+w).trim();});
    const xml=t=>t.replace(/[<>&]/g,c=>({'<':'&lt;','>':'&gt;','&':'&amp;'}[c]));
    const h=Math.max(420,210+wordLines.length*42);
    const markup='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 '+h+'"><rect width="960" height="'+h+'" rx="32" fill="#151616"/><text x="50" y="52" font-family="monospace" font-size="16" fill="#a4b2ac">VEDANT GHARAT / PERSPECTIVES</text>'+wordLines.map((s,i)=>'<text x="50" y="'+(135+i*42)+'" fill="#ededeb" font-family="Arial,sans-serif" font-size="29">'+xml(s)+'</text>').join('')+'<path d="M50 '+(h-68)+'h860" stroke="#444" stroke-dasharray="3 4"/><text x="50" y="'+(h-33)+'" font-family="monospace" font-size="15" fill="#aaa">FIELD NOTE / '+card.id.replace('perspective-','')+'</text></svg>';
    const url=URL.createObjectURL(new Blob([markup],{type:'image/svg+xml'}));const a=document.createElement('a');a.href=url;a.download=card.id+'.svg';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),5000);
  }
  document.addEventListener('click',e=>{
    const b=e.target.closest?.('button');if(!b)return;
    if(b.hasAttribute('data-cf-share'))share(b,location.href,document.title);
    if(b.hasAttribute('data-cf-quote-share')){const c=b.closest('.cf-quote');const u=new URL(location.href);u.hash=c.id;share(b,u.href,c.querySelector('p').textContent);}
    if(b.hasAttribute('data-cf-download'))download(b.closest('.cf-quote'));
  });
})();
