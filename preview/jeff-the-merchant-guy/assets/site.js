// Jeff the Merchant Guy. No libraries.
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
/* the lineup: press a name, see the machine */
$$(".tabs button").forEach(b=>b.addEventListener("click",()=>{
  $$(".tabs button").forEach(x=>x.setAttribute("aria-pressed",String(x===b)));
  $$(".show img").forEach(i=>i.classList.toggle("on",i.dataset.k===b.dataset.k));
}));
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
