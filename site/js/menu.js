/* Site menu: desktop panels and mobile drawer. Shared by every page. */
(()=>{
const hd=document.getElementById('top');if(!hd)return;
const scrim=document.querySelector('.mm-scrim');
addEventListener('scroll',()=>hd.classList.toggle('s',scrollY>10),{passive:true});

/* mark the current page in panels and drawer */
const here=document.body.dataset.page;
if(here)hd.querySelectorAll('[data-p]').forEach(a=>{if(a.dataset.p===here)a.setAttribute('aria-current','page')});

/* desktop panels */
const btns=[...hd.querySelectorAll('.mm-btn')];
const fine=matchMedia('(hover:hover) and (pointer:fine)');
let open=null,tIn=0,tOut=0;
const panelOf=b=>document.getElementById(b.getAttribute('aria-controls'));
const close=(focus)=>{if(!open)return;const b=open;b.setAttribute('aria-expanded','false');panelOf(b).hidden=true;scrim.hidden=true;open=null;if(focus)b.focus()};
const show=b=>{if(open===b)return;if(open){open.setAttribute('aria-expanded','false');panelOf(open).hidden=true}
 b.setAttribute('aria-expanded','true');panelOf(b).hidden=false;scrim.hidden=false;open=b};
btns.forEach(b=>{
 const li=b.parentElement;
 b.addEventListener('click',()=>{clearTimeout(tIn);open===b?close():show(b)});
 li.addEventListener('pointerenter',e=>{if(e.pointerType!=='mouse'||!fine.matches)return;clearTimeout(tOut);tIn=setTimeout(()=>show(b),open?0:90)});
 li.addEventListener('pointerleave',e=>{if(e.pointerType!=='mouse'||!fine.matches)return;clearTimeout(tIn);tOut=setTimeout(()=>{if(open===b)close()},180)});
 li.addEventListener('focusout',e=>{if(open===b&&!li.contains(e.relatedTarget))close()});
 b.addEventListener('keydown',e=>{if(e.key==='ArrowDown'&&open!==b){e.preventDefault();show(b);const f=panelOf(b).querySelector('a');f&&f.focus()}});
});
scrim.addEventListener('click',()=>close());
addEventListener('keydown',e=>{if(e.key==='Escape'){if(open)close(true);else if(dr&&!dr.hidden)toggleDrawer(false,true)}});

/* mobile drawer */
const bg=document.getElementById('mburger'),dr=document.getElementById('mdrawer');
const toggleDrawer=(o,focus)=>{dr.hidden=!o;bg.setAttribute('aria-expanded',o);bg.setAttribute('aria-label',o?'Close menu':'Open menu');document.body.classList.toggle('mm-lock',o);if(focus)bg.focus()};
bg.addEventListener('click',()=>toggleDrawer(dr.hidden));
dr.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>toggleDrawer(false)));
/* open the drawer group for the current section */
if(here)dr.querySelectorAll('details').forEach(d=>{if(d.querySelector(`[data-p="${CSS.escape(here)}"]`))d.open=true});
matchMedia('(min-width:1141px)').addEventListener('change',m=>{if(m.matches)toggleDrawer(false)});
})();
