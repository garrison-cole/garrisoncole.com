// Jeff the Merchant Guy. No libraries.
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const calm=matchMedia("(prefers-reduced-motion:reduce)").matches,root=document.documentElement;
/* the tap: runs once on its own after two seconds, again whenever the card is pressed */
const tap=$("#tap");
if(tap){
  const scr=$("#scr"),scr2=$("#scr2");let t=[],ran=false;
  const beep=()=>{try{const a=new(window.AudioContext||webkitAudioContext)(),o=a.createOscillator(),g=a.createGain();o.frequency.value=1245;g.gain.setValueAtTime(.03,a.currentTime);g.gain.exponentialRampToValueAtTime(.0001,a.currentTime+.14);o.connect(g).connect(a.destination);o.start();o.stop(a.currentTime+.15);o.onended=()=>a.close()}catch{}};
  const run=mine=>{t.forEach(clearTimeout);t=[];ran=true;root.classList.remove("on","done");scr.textContent="Tap to pay";scr2.textContent="sample sale";void tap.offsetWidth;
    const go=()=>{root.classList.add("on");scr.textContent="Approved";scr2.textContent="printing";if(mine)beep()};
    if(calm){go();root.classList.add("done");scr2.textContent="see the receipt";return}
    t.push(setTimeout(go,mine?20:0),setTimeout(()=>{root.classList.add("done")},900),setTimeout(()=>{scr2.textContent="tap again?"},2300))};
  $("#card").addEventListener("click",()=>run(true));
  setTimeout(()=>{if(!ran)run(false)},calm?0:2000);
}
/* the statement reader */
$$(".stmt button").forEach(b=>b.addEventListener("click",()=>{$$(".stmt button").forEach(x=>x.setAttribute("aria-expanded",String(x===b)));$$(".ans").forEach(a=>a.classList.toggle("show",a.id===b.getAttribute("aria-controls")))}));
$$("[data-line]").forEach(a=>a.addEventListener("click",()=>{const l=$("#line");if(l)l.value=a.dataset.line}));
/* the match */
const SETUPS={a:["k1,k3","A full station up front, and a handheld that goes to the table."],b:["k1,k2","A countertop station with a screen that faces your customer."],c:["k3","One handheld that takes the card and prints the receipt right in the driveway."],d:["k1,k2,k3","The same setup at every counter, so your people only learn it once."]};
const pick=k=>{const[g,t]=SETUPS[k];$$(".chip").forEach(c=>c.setAttribute("aria-pressed",String(c.dataset.k===k)));$$(".kit g").forEach(x=>x.classList.toggle("lit",g.split(",").includes(x.id)));const o=$("#out");o.textContent=t;const s=document.createElement("small");s.textContent="That's where I'd start looking. Your statement and your floor decide the rest.";o.append(s)};
if($("#out")){$$(".chip").forEach(c=>c.addEventListener("click",()=>pick(c.dataset.k)));pick("a")}
/* the form: three taps, then where to reach you. The preview sends nothing. */
const form=$("#form");
if(form){
  const steps=$$("fieldset",form),back=$("#back"),step=$("#step");let at=0;
  const show=(n,focus)=>{at=n;steps.forEach((f,i)=>f.hidden=i!==n);back.hidden=n===0;step.textContent=n<3?`${n+1} of 4`:"Last one";if(focus)$("input",steps[n]).focus({preventScroll:true})};
  $$("input[type=radio]",form).forEach(r=>{r.addEventListener("change",()=>{$(`[data-t="${r.name}"]`).textContent=r.value});
    r.addEventListener("click",e=>{if(e.detail)setTimeout(()=>show(Math.min(at+1,3)),180)});
    r.addEventListener("keydown",e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();r.checked=true;r.dispatchEvent(new Event("change"));show(Math.min(at+1,3),true)}})});
  back.addEventListener("click",()=>show(at-1,true));
  form.addEventListener("submit",e=>{e.preventDefault();const n=form.elements.name.value.trim(),r=form.elements.reach.value.trim(),err=$("#err");
    if(!n){err.textContent="What's your name?";form.elements.name.focus();return}
    if(!/@.+\./.test(r)&&r.replace(/\D/g,"").length<10){err.textContent="I need a phone number or an email to reach you.";form.elements.reach.focus();return}
    location.href=form.getAttribute("action")});
  show(0);
}
/* phone bar: out of the way while a button or the form is already on screen */
const bar=$("#bar");
if(bar&&"IntersectionObserver"in window){const on=new Set();const io=new IntersectionObserver(es=>{es.forEach(e=>e.isIntersecting?on.add(e.target):on.delete(e.target));bar.classList.toggle("off",on.size>0)});[$(".hero .acts"),$(".says"),$("#start")].forEach(x=>x&&io.observe(x))}
