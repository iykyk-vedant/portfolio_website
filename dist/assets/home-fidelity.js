(() => {
  const role=document.querySelector('[data-role-cycle]');
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');
  let timer=0, at=0;
  const words=['SOFTWARE ENGINEER.','OPEN SOURCE.','PRODUCT BUILDER.'];
  function refresh(){
    clearInterval(timer);
    if (!role || reduced.matches || document.hidden) return;
    timer=setInterval(()=>{
      at=(at+1)%words.length;
      const out=document.createElement('span');out.className='role-out';out.textContent=role.textContent;
      role.parentElement.append(out);
      const leaving=out.animate([{opacity:1,filter:'blur(0)',transform:'translateY(0)'},{opacity:0,filter:'blur(7px)',transform:'translateY(-7px)'}],{duration:980,easing:'ease'});
      leaving.onfinish=leaving.oncancel=()=>out.remove();
      role.textContent=words[at];
      role.animate([{opacity:0,filter:'blur(8px)',transform:'translateY(9px)'},{opacity:1,filter:'blur(0)',transform:'translateY(0)'}],{duration:980,easing:'ease'});
    },2000);
  }
  if (role && typeof role.animate==='function') {
    refresh();document.addEventListener('visibilitychange',refresh);reduced.addEventListener?.('change',refresh);
  }
  const slider=document.querySelector('[data-slide-contact]');
  if (slider) {
    slider.closest('label').classList.add('is-ready');
    slider.addEventListener('change',()=>{if(Number(slider.value)>=94)location.assign('/contact');else slider.value=0;});
  }
})();
