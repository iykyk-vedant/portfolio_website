/* All forms are local demos. This script makes no network requests. */
(() => {
  'use strict';
  const pf=document.querySelector('.pf'); if(!pf)return;
  const one=(s,n=pf)=>n.querySelector(s), all=(s,n=pf)=>[...n.querySelectorAll(s)];
  let timer; const say=(msg)=>{const el=one('.pf-status');if(!el)return;el.textContent=msg;clearTimeout(timer);timer=setTimeout(()=>el.textContent='',3200)};
  async function copy(s){
    try {if(navigator.clipboard?.writeText){await navigator.clipboard.writeText(s);say('Copied to clipboard.');return}}catch(_){}
    let t=document.createElement('textarea');t.value=s;t.style.cssText='position:fixed;bottom:0;left:0;width:2px;height:2px;opacity:0';document.body.append(t);t.select();
    let ok=false;try{ok=document.execCommand('copy')}catch(_){}t.remove();say(ok?'Copied to clipboard.':'Copy unavailable. Select the visible text to copy it.');
  }
  all('[data-pf-copy]').forEach(b=>b.addEventListener('click',()=>copy(b.dataset.pfCopy)));
  all('[data-pf-service]').forEach(btn=>btn.addEventListener('click',()=>{
    all('[data-pf-service]').forEach(b=>b.setAttribute('aria-pressed',String(b===btn)));
    all('[data-pf-pane]').forEach(p=>p.hidden=p.dataset.pfPane!==btn.dataset.pfService);
  }));
  const draft=one('#pf-draft');
  if(draft){
    const head=one('#pf-contact-title'),preview=one('.pf-preview'),sub=draft.elements.subject,body=draft.elements.message;
    let mode='message',buffers={message:['',''],meeting:['','']};
    all('[data-pf-tab]').forEach(b=>b.onclick=()=>{
      const next=b.dataset.pfTab;if(next===mode)return;buffers[mode]=[sub.value,body.value];mode=next;
      all('[data-pf-tab]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
      const meeting=mode==='meeting';head.replaceChildren(document.createTextNode(meeting?'Plan a ':'Start a '));let em=document.createElement('em');em.textContent=meeting?'meeting.':'conversation.';head.append(em);
      one('#pf-sub-label').textContent=meeting?'Preferred time and timezone':'Subject';sub.placeholder=meeting?'Preferred time + timezone *':'Subject *';one('#pf-note-label').textContent=meeting?'Meeting agenda':'Message';body.placeholder=meeting?'What would you like to discuss? *':'Your message *';
      [sub.value,body.value]=buffers[mode];preview.hidden=true;
    });
    draft.addEventListener('input',()=>preview.hidden=true);
    draft.onsubmit=e=>{e.preventDefault();if(!draft.reportValidity())return;const f=new FormData(draft);one('pre',preview).textContent=[mode==='meeting'?'Meeting request draft':'Message draft','From: '+f.get('name')+' <'+f.get('email')+'>',(mode==='meeting'?'Preferred time: ':'Subject: ')+f.get('subject'),'',f.get('message')].join('\n');preview.hidden=false;say('Draft ready. Nothing was sent.');};
    one('#pf-copy-draft').onclick=()=>copy(one('pre',preview).textContent);
  }
  all('[data-pf-close]').forEach(b=>b.onclick=()=>b.closest('dialog').close());
  all('dialog').forEach(d=>d.addEventListener('click',e=>{if(e.target!==d)return;let r=d.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)d.close()}));
  const sdialog=one('#pf-support-dialog');
  if(sdialog)all('[data-pf-support]').forEach(b=>b.onclick=()=>{one('#pf-support-note').textContent='Sample '+b.closest('article').querySelector('h3').textContent+' support slot.';sdialog.showModal()});
  const dlg=one('#pf-sketch-dialog');if(!dlg)return;
  const form=one('form',dlg),c=one('canvas',dlg),g=c.getContext('2d'),grid=one('#pf-sketch-grid'),key='vedant.sketchbook.v1';
  let ink='#202020',erase=false,strokes=[],redo=[],active=null,records=[];
  const bound=(v,a,b)=>Math.max(a,Math.min(v,b));
  try{const saved=JSON.parse(localStorage.getItem(key)||'[]');if(Array.isArray(saved))records=saved.filter(n=>typeof n?.name==='string'&&typeof n.note==='string'&&typeof n.pic==='string'&&/^data:image\/png;base64,[a-zA-Z0-9+/=]+$/.test(n.pic)&&n.pic.length<650000).slice(0,12)}catch(_){}
  function paint(){
    g.fillStyle=form.elements.paper.value;g.fillRect(0,0,c.width,c.height);g.lineJoin=g.lineCap='round';
    for(const line of strokes){g.strokeStyle=g.fillStyle=line.eraser?form.elements.paper.value:line.ink;g.lineWidth=line.width;
      if(line.points.length===1){let [x,y]=line.points[0];g.beginPath();g.arc(x,y,line.width/2,0,2*Math.PI);g.fill();continue}
      g.beginPath();line.points.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.stroke()}
    one('[data-pf-tool="undo"]',form).disabled=!strokes.length;one('[data-pf-tool="redo"]',form).disabled=!redo.length;
  }
  const coords=e=>{let r=c.getBoundingClientRect();return [bound((e.clientX-r.left)*c.width/r.width,0,c.width),bound((e.clientY-r.top)*c.height/r.height,0,c.height)]};
  c.onpointerdown=e=>{if(active!==null||e.button!==0||strokes.length>=160)return;e.preventDefault();active=e.pointerId;c.setPointerCapture(active);redo=[];strokes.push({ink,width:Number(form.elements.width.value),eraser:erase,points:[coords(e)]});paint()};
  c.onpointermove=e=>{if(e.pointerId!==active)return;let p=strokes.at(-1).points;if(p.length<650)p.push(coords(e));paint()};
  c.onpointerup=c.onpointercancel=c.onlostpointercapture=e=>{if(e.pointerId===active)active=null};
  function selectInk(){all('[data-pf-ink]').forEach(b=>b.setAttribute('aria-pressed',String(!erase&&ink===b.dataset.pfInk)));one('[data-pf-tool="erase"]').setAttribute('aria-pressed',String(erase))}
  all('[data-pf-ink]').forEach(b=>b.onclick=()=>{ink=b.dataset.pfInk;erase=false;selectInk()});
  all('[data-pf-tool]').forEach(b=>b.onclick=()=>{
    const t=b.dataset.pfTool;if(t==='undo'&&strokes.length)redo.push(strokes.pop());if(t==='redo'&&redo.length)strokes.push(redo.pop());if(t==='reset'){strokes=[];redo=[]}
    if(t==='erase')erase=!erase;selectInk();paint();
  });
  form.elements.paper.oninput=paint;
  one('[data-pf-draw]').onclick=()=>{dlg.showModal();selectInk();paint()};
  function render(){
    all('[data-pf-personal]',grid).forEach(el=>el.remove());let frag=document.createDocumentFragment();
    records.forEach((r,i)=>{let card=document.createElement('article');card.className='pf-sketch-card';card.dataset.pfPersonal='true';let art=document.createElement('div');art.className='pf-sketch-art';let img=document.createElement('img');img.src=r.pic;img.alt='Local sketch by '+r.name;art.append(img);let h=document.createElement('h2');h.textContent=r.name;let small=document.createElement('small');small.textContent=' · this browser';h.append(small);let note=document.createElement('p');note.textContent=r.note;let remove=document.createElement('button');remove.type='button';remove.textContent='Remove my sketch';remove.onclick=()=>{const newer=records.filter((_,j)=>j!==i);try{localStorage.setItem(key,JSON.stringify(newer));records=newer;render();say('Removed from this browser.')}catch(_){say('Browser storage is unavailable.')}};card.append(art,h,note,remove);frag.append(card)});grid.prepend(frag);
  }
  form.onsubmit=e=>{e.preventDefault();if(!form.reportValidity())return;const name=form.elements.nickname.value.trim();if(!name){form.elements.nickname.focus();return}
    if(records.length>=12){say('Local gallery is full. Remove one sketch first.');return}
    let pic=c.toDataURL('image/png'),newer=[{name,note:form.elements.note.value.trim(),pic},...records];
    try{localStorage.setItem(key,JSON.stringify(newer))}catch(_){say('Could not save. Browser storage is full or unavailable.');return}
    records=newer;render();dlg.close();form.reset();strokes=[];redo=[];erase=false;ink='#202020';paint();say('Sketch saved to this browser only.');
  };
  render();selectInk();paint();
})();
