/* Inner pages: FAQ accordions, scroll reveal, forms, and the interactive tools
   rendered by sitegen/tools.py. Nothing a visitor enters is sent anywhere, except the
   contact form when an endpoint is configured. */
(()=>{
const $$=(s,r=document)=>[...r.querySelectorAll(s)];
const store={get(k){try{return JSON.parse(localStorage.getItem(k))}catch(_){return null}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(_){}},del(k){try{localStorage.removeItem(k)}catch(_){}}};
const tpl=(root,cls)=>{const t=root.querySelector('template.'+cls);return t?t.innerHTML:''};
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function printSection(el){const sec=el.closest('main>section');document.body.classList.add('print-only');sec.classList.add('printing');
 const done=()=>{document.body.classList.remove('print-only');sec.classList.remove('printing');removeEventListener('afterprint',done)};addEventListener('afterprint',done);window.print();setTimeout(done,1500)}
async function copyText(btn,text){try{await navigator.clipboard.writeText(text);const o=btn.textContent;btn.textContent='Copied';setTimeout(()=>btn.textContent=o,1600)}catch(_){btn.textContent='Copy not available'}}

/* FAQ accordions */
$$('.faq button').forEach(b=>b.addEventListener('click',()=>{const f=b.closest('.faq'),o=!f.classList.contains('on');f.classList.toggle('on',o);b.setAttribute('aria-expanded',o)}));

/* scroll reveal */
const els=$$('.rv');
if('IntersectionObserver' in window){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -6% 0px'});els.forEach(el=>io.observe(el))}else els.forEach(el=>el.classList.add('in'));

/* self-checks: PHQ-9, GAD-7, AUDIT-C, CAGE-AID */
$$('form.sc').forEach(f=>{
 const bands=JSON.parse(f.dataset.bands),qs=$$('.q',f),ci=+f.dataset.crisisItem,slot=f.querySelector('.crisisslot'),res=f.querySelector('.tresult'),prog=f.querySelector('.tprog');
 const max=bands[bands.length-1][1];
 const val=q=>{const c=q.querySelector('input:checked');return c?+c.value:null};
 const upd=()=>{const n=qs.filter(q=>val(q)!==null).length;prog.textContent=n+' of '+qs.length+' answered';
  if(ci>=0){const v=val(qs[ci]);slot.innerHTML=v>0?tpl(f,'crisis-t'):''}};
 f.addEventListener('change',e=>{e.target.closest('.q').classList.remove('miss');upd()});
 f.addEventListener('submit',e=>{e.preventDefault();const miss=qs.filter(q=>val(q)===null);
  qs.forEach(q=>q.classList.toggle('miss',miss.includes(q)));
  if(miss.length){prog.textContent='Please answer question '+(qs.indexOf(miss[0])+1)+' and any others left blank.';miss[0].querySelector('input').focus();return}
  const s=qs.reduce((a,q)=>a+val(q),0),b=bands.find(x=>s>=x[0]&&s<=x[1]);
  res.innerHTML='<p class="score">'+s+'<small>out of '+max+'</small></p><h3>'+esc(b[2])+'</h3><p>'+esc(b[3])+'</p>'+tpl(f,'tnext-t');
  res.focus()});
 upd()});

/* signs checklists */
$$('.tool.sg').forEach(t=>{
 const rules=JSON.parse(t.dataset.rules),slot=t.querySelector('.crisisslot'),res=t.querySelector('.tresult');
 t.addEventListener('change',()=>{const on=$$('input:checked',t);slot.innerHTML=on.some(i=>i.dataset.urgent)?tpl(t,'crisis-t'):'';
  if(!on.length){res.innerHTML='';return}
  const r=rules.find(x=>on.length>=x[0]);if(!r){res.innerHTML='';return}
  res.innerHTML='<p class="kickd">'+on.length+' ticked</p><h3>'+esc(r[1])+'</h3><p>'+esc(r[2])+'</p>'+tpl(t,'tnext-t')})});

/* level-of-care finder */
$$('form.lf').forEach(f=>{
 const R=JSON.parse(f.dataset.results),res=f.querySelector('.tresult'),qs=$$('.q',f);
 const g=k=>{const c=f.querySelector('[name=lf-'+k+']:checked');return c?c.value:null};
 const show=k=>{const r=R[k];res.innerHTML='<p class="kickd">Suggested starting point</p><h3>'+esc(r[0])+'</h3><p>'+r[1]+'</p>'+(r[2]?'<div class="tnext"><a class="btn" href="'+r[2]+'">Read about it</a><a class="btn light" href="'+f.dataset.call+'">Call '+esc(f.dataset.num)+'</a></div>':'')};
 const step=()=>{const now=g('now'),wd=g('wd'),day=g('day');
  qs.forEach((q,i)=>q.hidden=(i>0&&now!=='no')||(i>1&&wd!=='no'));
  if(now==='yes')return show('now');
  if(!now||!wd){res.innerHTML='';return}
  if(wd==='yes')return show('wd');
  if(!day){res.innerHTML='';return}
  show(day==='most'?'php':day==='some'?'iop':'op')};
 f.addEventListener('change',step);f.addEventListener('submit',e=>e.preventDefault());step()});

/* tabs and schedules (ARIA tabs with arrow keys) */
$$('.tool.tabs').forEach(t=>{
 t.classList.add('js-tabs');const tabs=$$('[role=tab]',t),panels=$$('[role=tabpanel]',t),prev=t.querySelector('.sp'),next=t.querySelector('.sn');
 const sel=(i,focus)=>{tabs.forEach((b,j)=>{const on=i===j;b.setAttribute('aria-selected',on);b.tabIndex=on?0:-1;panels[j].hidden=!on});if(focus)tabs[i].focus();
  if(prev){prev.disabled=i===0;next.disabled=i===tabs.length-1}};
 tabs.forEach((b,i)=>{b.addEventListener('click',()=>sel(i));b.addEventListener('keydown',e=>{const k={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];
  if(k){e.preventDefault();sel((i+k+tabs.length)%tabs.length,true)}else if(e.key==='Home'){e.preventDefault();sel(0,true)}else if(e.key==='End'){e.preventDefault();sel(tabs.length-1,true)}})});
 const cur=()=>tabs.findIndex(b=>b.getAttribute('aria-selected')==='true');
 if(prev){prev.addEventListener('click',()=>sel(Math.max(0,cur()-1)));next.addEventListener('click',()=>sel(Math.min(tabs.length-1,cur()+1)))}
 sel(0)});

/* checklists: what to bring, referral documents */
$$('.tool.cl').forEach(t=>{
 const key='bw-cl-'+t.dataset.key,boxes=$$('input[type=checkbox]',t),prog=t.querySelector('.clprog');
 const saved=store.get(key)||[];boxes.forEach(b=>b.checked=saved.includes(+b.dataset.i));
 const upd=()=>{const on=boxes.filter(b=>b.checked);prog.textContent=on.length+' of '+boxes.length+' done';return on};
 t.addEventListener('change',()=>store.set(key,upd().map(b=>+b.dataset.i)));
 t.addEventListener('click',e=>{const a=e.target.closest('[data-act]');if(!a)return;
  if(a.dataset.act==='print')printSection(t);
  if(a.dataset.act==='clear'){boxes.forEach(b=>b.checked=false);store.del(key);upd()}
  if(a.dataset.act==='copy'){const txt=$$('.clg',t).map(g=>g.querySelector('h3').textContent+'\n'+$$('li',g).map(li=>(li.querySelector('input').checked?'[x] ':'[ ] ')+li.textContent.trim()).join('\n')).join('\n\n');copyText(a,txt)}});
 upd()});

/* safety plan, saved on this device only */
$$('.tool.spl').forEach(t=>{
 const key='bw-safety-plan',tas=$$('textarea',t),saved=store.get(key)||{};
 tas.forEach(a=>{a.value=saved[a.dataset.k]||''});
 t.addEventListener('input',()=>{const o={};tas.forEach(a=>{if(a.value.trim())o[a.dataset.k]=a.value});store.set(key,o)});
 t.addEventListener('click',e=>{const a=e.target.closest('[data-act]');if(!a)return;if(a.dataset.act==='print')printSection(t);
  if(a.dataset.act==='clear'){tas.forEach(x=>x.value='');store.del(key)}})});

/* condition finder: search + filter chips */
$$('.fwrap').forEach(w=>{
 const q=w.querySelector('input[type=search]'),chips=$$('.fchips button',w),cards=$$('.lcard',w),groups=$$('.fgroup',w),cnt=w.querySelector('.fcount');let f='all';
 const run=()=>{const s=q.value.trim().toLowerCase();let n=0;
  cards.forEach(c=>{const ok=(f==='all'||(c.dataset.tags||'').split(' ').includes(f))&&(!s||c.textContent.toLowerCase().includes(s)||(c.dataset.tags||'').includes(s));c.hidden=!ok;if(ok)n++});
  groups.forEach(g=>g.hidden=!$$('.lcard',g).some(c=>!c.hidden));
  cnt.textContent=n?(n+' shown'):'No match. Try another word, or call us: we treat more than is listed here.'};
 q.addEventListener('input',run);
 chips.forEach(b=>b.addEventListener('click',()=>{f=b.dataset.f;chips.forEach(x=>x.setAttribute('aria-pressed',x===b));run()}));run()});

/* forms (contact, insurance check): post to data-endpoint when one is set (see sitegen/README.md) */
$$('form[data-endpoint]').forEach(f=>{
 const msg=f.querySelector('.msg');
 f.addEventListener('submit',async e=>{e.preventDefault();msg.className='msg';
  const bad=[...f.querySelectorAll('[required]')].filter(x=>!x.value.trim()||(x.type==='email'&&!/^\S+@\S+\.\S+$/.test(x.value))||(x.type==='checkbox'&&!x.checked));
  f.querySelectorAll('[aria-invalid]').forEach(x=>x.removeAttribute('aria-invalid'));
  if(bad.length){bad.forEach(x=>x.setAttribute('aria-invalid','true'));msg.classList.add('err');msg.textContent='Please fill in the highlighted fields.';bad[0].focus();return}
  const ep=f.dataset.endpoint;
  if(!ep){msg.classList.add('err');msg.innerHTML='Online forms are not switched on yet. Please call <a href="tel:+18185383060">818-538-3060</a>, any time, day or night.';return}
  const btn=f.querySelector('button[type=submit]');btn.disabled=true;msg.textContent='Sending…';
  try{const r=await fetch(ep,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}});if(!r.ok)throw 0;f.reset();msg.textContent=f.dataset.thanks||'Thank you. We will be in touch soon.'}
  catch(_){msg.classList.add('err');msg.innerHTML='Sorry, that did not send. Please call <a href="tel:+18185383060">818-538-3060</a>.'}
  finally{btn.disabled=false}})});
})();
