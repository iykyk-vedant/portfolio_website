const trigger=document.querySelector('.nav-toggle');
const menu=document.getElementById('primary-nav');
if(trigger&&menu){
 const show=(open)=>{trigger.setAttribute('aria-expanded',String(open));menu.classList.toggle('open',open)};
 trigger.addEventListener('click',()=>show(trigger.getAttribute('aria-expanded')!=='true'));
 document.addEventListener('keydown',(e)=>{if(e.key==='Escape'&&trigger.getAttribute('aria-expanded')==='true'){show(false);trigger.focus()}});
 menu.addEventListener('click',(e)=>{if(e.target.closest('a'))show(false)});
}
const filters=document.querySelector('.filters');
if(filters){
  const buttons=[...filters.querySelectorAll('[data-filter]')], cards=[...document.querySelectorAll('.filtered [data-group]')];
  for(const b of buttons) b.addEventListener('click',()=>{
    for(const peer of buttons) peer.setAttribute('aria-pressed', String(peer===b));
    for(const c of cards) c.hidden=!(b.dataset.filter==='All'||c.dataset.group===b.dataset.filter);
  });
}
const copy=document.querySelector('[data-copy-email]');
if(copy) copy.addEventListener('click',async ()=>{
  const status=document.querySelector('[data-copy-status]');
  const address=document.querySelector('.contact-actions a[href^="mailto:"]').getAttribute('href').slice(7);
  try{await navigator.clipboard.writeText(address);status.textContent='Email copied.'}
  catch{status.textContent=address}
});
const form=document.querySelector('[data-guestbook]');
if(form){
  const key='vedant-preview-notes';
  let notes=[];
  try{const saved=JSON.parse(localStorage.getItem(key)||'[]');if(Array.isArray(saved))notes=saved.filter(n=>typeof n==='string').slice(0,8)}catch{}
  const draw=()=>form.querySelector('ul').replaceChildren(...notes.map(note=>{const li=document.createElement('li');li.textContent=note;return li}));
  form.addEventListener('submit',e=>{
    e.preventDefault(); const field=form.querySelector('input');const note=field.value.trim();if(!note)return;
    notes=[note,...notes].slice(0,8);try{localStorage.setItem(key,JSON.stringify(notes))}catch{}
    field.value='';draw();
  });
  draw();
}
