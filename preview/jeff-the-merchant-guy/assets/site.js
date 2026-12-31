// Jeff the Merchant Guy. No libraries.
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
/* press a name, see its panel: the Clover lineup and the three ways to price */
$$(".tabs button").forEach(b=>b.addEventListener("click",()=>{
  const g=b.closest(".tabs"),box=g.parentElement;
  $$("button",g).forEach(x=>x.setAttribute("aria-pressed",String(x===b)));
  $$(".show>[data-k]",box).forEach(i=>i.classList.toggle("on",i.dataset.k===b.dataset.k));
}));
/* the calculator: their fees, and how much a 4% card price could cover. Never shows more than the fees they typed. */
const cs=$("#c-sales"),cf=$("#c-fees");
if(cs&&cf){
  const GAP=.04,num=i=>Math.min(Number(i.value.replace(/[^\d.]/g,""))||0,1e8),usd=n=>"$"+Math.round(n).toLocaleString("en-US");
  const run=()=>{
    const s=num(cs),f=num(cf),set=(a,b,c,d)=>{$("#c-pay").textContent=a;$("#c-year").textContent=b;$("#c-cover").textContent=c;$("#c-left").textContent=d};
    if(!s||!f)return set("$0","From your last statement","$0","Fill in both numbers");
    if(f>=s)return set(usd(f),"That’s more than your card sales","$0","Check those two numbers");
    const c=Math.min(f,s*GAP);
    set(usd(f),"About "+usd(f*12)+" a year","up to "+usd(c),c<f?"That leaves about "+usd(f-c)+" for you, before any program fees":"That’s all of it, before any program fees");
  };
  [cs,cf].forEach(i=>{i.addEventListener("input",run);i.addEventListener("focus",()=>i.select());i.addEventListener("blur",()=>{const n=num(i);i.value=n?usd(n):""})});
  run();
}
/* the form. The preview sends nothing. */
const form=$("#form");
if(form)form.addEventListener("submit",e=>{
  e.preventDefault();
  const name=$("#f-name"),reach=$("#f-reach"),err=$("#err"),r=reach.value.trim();
  if(!name.value.trim()){err.textContent="Add your name so Jeff knows who he's calling.";name.focus();return}
  if(!/@.+\./.test(r)&&r.replace(/\D/g,"").length<10){err.textContent="Add a phone number or an email so Jeff can reach you.";reach.focus();return}
  form.reset();form.hidden=true;$("#sent").hidden=false;$("#sent").focus();
});
/* phone bar: steps aside while a call button or the form is on screen */
const bar=$("#bar");
if(bar&&"IntersectionObserver"in window){const on=new Set();const io=new IntersectionObserver(es=>{es.forEach(e=>e.isIntersecting?on.add(e.target):on.delete(e.target));bar.classList.toggle("off",on.size>0)});[$(".hero"),$("#start")].forEach(x=>x&&io.observe(x))}
