/* Calendar choices draft an email. No calendar reads, sends, or bookings. */
(() => {
  'use strict';
  const panel = document.querySelector('[data-meeting-picker]');
  if (!panel) return;
  const find = selector => panel.querySelector(selector);
  const tabs = [...document.querySelectorAll('[data-pf-tab]')];
  const compose = document.getElementById('contact-message');
  function setTab(meeting) {
    panel.hidden = !meeting;
    compose.hidden = meeting;
    tabs.forEach(btn => btn.setAttribute('aria-pressed', String((btn.dataset.pfTab === 'meeting') === meeting)));
  }
  tabs.forEach(btn => btn.addEventListener('click', () => {
    setTab(btn.dataset.pfTab === 'meeting');
    if (btn.dataset.pfTab !== 'meeting' && location.hash === '#meeting') {
      history.replaceState(null, '', location.pathname + location.search);
    }
  }));
  function openFromHash() {
    if (location.hash !== '#meeting') return;
    setTab(true);
    requestAnimationFrame(() => panel.scrollIntoView({block: 'start'}));
  }
  window.addEventListener('hashchange', openFromHash);
  const dayMs = 86400000;
  const timeZone = 'Asia/Kolkata';
  const clock = new Intl.DateTimeFormat('en-GB', {
    timeZone, year:'numeric', month:'numeric', day:'numeric', hour:'2-digit', minute:'2-digit', hourCycle:'h23'
  });
  const formats = {
    month: new Intl.DateTimeFormat('en', {timeZone:'UTC', month:'long', year:'numeric'}),
    short: new Intl.DateTimeFormat('en', {timeZone:'UTC', weekday:'short', month:'short', day:'numeric'}),
    long: new Intl.DateTimeFormat('en', {timeZone:'UTC', weekday:'long', month:'long', day:'numeric', year:'numeric'})
  };
  function istNow() {
    const parts = Object.fromEntries(clock.formatToParts(new Date()).map(({type,value}) => [type, Number(value)]));
    return {day: Date.UTC(parts.year, parts.month-1, parts.day), minutes:parts.hour*60+parts.minute};
  }
  const monthOf = day => {
    const date = new Date(day);
    return Date.UTC(date.getUTCFullYear(), date.getUTCMonth(), 1);
  };
  const addMonth = (day, delta) => {
    const date = new Date(day);
    return Date.UTC(date.getUTCFullYear(), date.getUTCMonth()+delta, 1);
  };
  let duration = 30;
  let hourFormat = 12;
  let start = null;
  const first = istNow();
  let day = first.day + (first.minutes >= 17*60+30 ? dayMs : 0);
  let month = monthOf(day);
  const grid = find('[data-mt-days]');
  const slots = find('[data-mt-slots]');
  const request = find('[data-mt-submit]');
  const choice = find('[data-mt-choice]');
  function timeLabel(value, format=hourFormat) {
    const h = Math.floor(value/60);
    const m = String(value%60).padStart(2,'0');
    return format === 24 ? String(h).padStart(2,'0')+':'+m : (h%12||12)+':'+m+(h<12?' am':' pm');
  }
  function syncRequest() {
    request.hidden = start === null;
    if (start === null) {
      request.removeAttribute('href');
      choice.textContent = 'Choose a time to continue.';
      return;
    }
    const when = formats.long.format(day)+', '+timeLabel(start,12)+' to '+timeLabel(start+duration,12)+' IST';
    choice.textContent = 'Selected: '+timeLabel(start)+' IST · '+duration+' min';
    const body = ['Hi Vedant,', '', 'Could we meet at the following time?', '', 'Preferred time: '+when, 'Duration: '+duration+' minutes', '', 'I’d like to discuss: ', '', 'Thanks!'].join('\n');
    request.href = 'mailto:'+panel.dataset.email+'?subject='+encodeURIComponent('Meeting request: '+formats.short.format(day))+'&body='+encodeURIComponent(body);
  }
  function drawTimes() {
    const now = istNow();
    const buttons = [];
    find('[data-mt-date]').textContent = formats.short.format(day);
    for(let t=9*60;t+duration<=18*60;t+=30){
      if(day<now.day || (day===now.day&&t<=now.minutes)) continue;
      const b=document.createElement('button');
      b.type='button'; b.className='pf-mt-slot';
      b.dataset.mtTime=String(t); b.textContent=timeLabel(t);
      b.setAttribute('aria-pressed',String(start===t));
      buttons.push(b);
    }
    if(!buttons.length){
      const note=document.createElement('p');
      note.className='pf-mt-note';note.textContent='No suggested times left on this date. Try another day.';
      buttons.push(note);
    }
    if(!buttons.some(b=>b.dataset.mtTime===String(start))) start=null;
    slots.replaceChildren(...buttons);
    slots.scrollTop=0;
    syncRequest();
  }
  function drawCalendar(focusDay) {
    const now=istNow();
    const limit=now.day+60*dayMs;
    find('[data-mt-month]').textContent=formats.month.format(month);
    find('[data-mt-nav="-1"]').disabled=month<=monthOf(now.day);
    find('[data-mt-nav="1"]').disabled=month>=monthOf(limit);
    const startDate=month-new Date(month).getUTCDay()*dayMs;
    const last=addMonth(month,1);
    const cells=[];
    for(let d=startDate;d<last;d+=dayMs){
      if(d<month){cells.push(document.createElement('span'));continue;}
      const b=document.createElement('button');
      b.type='button';b.className='pf-mt-day';b.dataset.mtDay=String(d);
      b.textContent=String(new Date(d).getUTCDate());
      b.setAttribute('aria-label',formats.long.format(d));
      b.setAttribute('aria-pressed',String(d===day));
      if(d===now.day) b.setAttribute('aria-current','date');
      b.disabled=d<now.day||d>limit;
      cells.push(b);
    }
    grid.replaceChildren(...cells);
    if(focusDay) grid.querySelector('[data-mt-day="'+day+'"]')?.focus({preventScroll:true});
  }
  grid.addEventListener('click',e=>{
    const b=e.target.closest('[data-mt-day]');
    if(!b||b.disabled) return;
    day=Number(b.dataset.mtDay);start=null;drawCalendar(true);drawTimes();
  });
  slots.addEventListener('click',e=>{
    const b=e.target.closest('[data-mt-time]');
    if(!b) return;
    start=Number(b.dataset.mtTime);
    slots.querySelectorAll('[data-mt-time]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
    syncRequest();
  });
  panel.querySelectorAll('[data-mt-nav]').forEach(b=>b.addEventListener('click',()=>{
    month=addMonth(month, Number(b.dataset.mtNav));
    day=Math.max(month,istNow().day);start=null;drawCalendar(false);drawTimes();
    if(b.disabled) grid.querySelector('[aria-pressed=true]')?.focus({preventScroll:true});
  }));
  panel.querySelectorAll('[data-mt-length]').forEach(b=>b.addEventListener('click',()=>{
    duration=Number(b.dataset.mtLength);start=null;
    panel.querySelectorAll('[data-mt-length]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
    drawTimes();
  }));
  panel.querySelectorAll('[data-mt-clock]').forEach(b=>b.addEventListener('click',()=>{
    hourFormat=Number(b.dataset.mtClock);
    panel.querySelectorAll('[data-mt-clock]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
    drawTimes();
  }));
  drawCalendar(false);
  drawTimes();
  openFromHash();
})();
