/* Safe Roads DVBE preview. Pure functions first, page wiring after.

Worked cases (today = 2026-12-26, a Saturday)
  plural(1,'message board')            -> '1 message board'
  plural(3,'light tower')              -> '3 light towers'
  join(['a'])                          -> 'a'
  join(['a','b'])                      -> 'a and b'
  join(['a','b','c'])                  -> 'a, b and c'
  clock('14:00') -> '2:00 PM'   clock('00:05') -> '12:05 AM'   clock('12:30') -> '12:30 PM'
  daysOut('2026-12-28','2026-12-26')   -> 2      daysOut('2026-12-25','2026-12-26') -> -1
  sayDay('2026-12-26','2026-12-26')    -> 'today'
  sayDay('2026-12-27','2026-12-26')    -> 'tomorrow'
  sayDay('2026-12-31','2026-12-26')    -> 'Thursday'
  sayDay('2027-01-14','2026-12-26')    -> 'January 14'
  closing('2026-12-28','2026-12-26')   -> true   (two days out)
  closing('2026-12-29','2026-12-26')   -> false  (three days out)
  closing('2026-12-25','2026-12-26')   -> false  (already past, see passed)
  jobName('03-1A2345')                 -> 'Contract 03-1A2345'
  jobName('Hwy 44 overlay')            -> 'Hwy 44 overlay'
  sayBid 2 message boards, 1 arrow board, 03-1A2345, Dec 31, 14:00
      -> '2 message boards and 1 arrow board for Contract 03-1A2345, bid Thursday at 2:00 PM.'
  sayRent 1 light tower, Red Bluff, Jan 4, 3 weeks
      -> '1 light tower in Red Bluff, starting January 4, for 3 weeks.'
*/
var SR=(function(){
  var DAY=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
  var MON=['January','February','March','April','May','June','July','August','September','October','November','December'];
  function plural(n,one){return n+' '+one+(n===1?'':'s')}
  function join(a){return a.length<2?a.join(''):a.slice(0,-1).join(', ')+' and '+a[a.length-1]}
  function utc(d){var p=d.split('-');return Date.UTC(+p[0],+p[1]-1,+p[2])}
  function daysOut(d,today){return Math.round((utc(d)-utc(today))/864e5)}
  function clock(t){var p=t.split(':'),h=+p[0];return (h%12||12)+':'+p[1]+(h<12?' AM':' PM')}
  function sayDay(d,today){var n=daysOut(d,today),x=new Date(utc(d));
    if(n===0)return 'today'; if(n===1)return 'tomorrow';
    if(n>1&&n<7)return DAY[x.getUTCDay()];
    return MON[x.getUTCMonth()]+' '+x.getUTCDate()}
  function passed(d,today){return !!d&&daysOut(d,today)<0}
  function closing(d,today){if(!d)return false;var n=daysOut(d,today);return n>=0&&n<=2}
  function jobName(s){s=s.trim();return /^[0-9]{2}-[0-9A-Za-z]{4,8}(?![0-9A-Za-z ])/.test(s)?'Contract '+s:s}
  function gear(q){var a=[];
    (q.items||[]).forEach(function(i){if(i.n>0)a.push(plural(i.n,i.one))});
    if(q.crew)a.push('a traffic control crew');
    (q.also||[]).forEach(function(s){a.push(s)});
    if(q.other&&q.other.trim())a.push(q.other.trim());
    return join(a)}
  function cap(s){return s.charAt(0).toUpperCase()+s.slice(1)}
  function sayBid(q,today){var g=gear(q);if(!g)return '';
    var s=cap(g);
    if(q.job&&q.job.trim())s+=' for '+jobName(q.job);
    if(q.date)s+=', bid '+sayDay(q.date,today)+(q.time?' at '+clock(q.time):'');
    s+='.';
    if(q.fill&&q.fill.trim())s+=' DVBE still to fill: '+q.fill.trim()+'.';
    return s}
  function sayRent(q,today){var g=gear(q);if(!g)return '';
    var s=cap(g);
    if(q.town&&q.town.trim())s+=' in '+q.town.trim();
    if(q.start)s+=', starting '+sayDay(q.start,today);
    if(q.long&&q.long.trim())s+=', for '+q.long.trim().replace(/^for /i,'');
    return s+'.'}
  return {plural:plural,join:join,clock:clock,daysOut:daysOut,sayDay:sayDay,passed:passed,closing:closing,jobName:jobName,sayBid:sayBid,sayRent:sayRent}
})();
if(typeof module!=='undefined')module.exports=SR;

if(typeof document!=='undefined')(function(){
  var d=document,q=function(s,r){return (r||d).querySelector(s)},all=function(s,r){return [].slice.call((r||d).querySelectorAll(s))};
  var still=matchMedia('(prefers-reduced-motion: reduce)').matches;
  function today(){var n=new Date();return n.getFullYear()+'-'+('0'+(n.getMonth()+1)).slice(-2)+'-'+('0'+n.getDate()).slice(-2)}

  /* The message board: three lines of eight characters, two screens, like the real ones. */
  var F={A:'01110100011000111111100011000110001',B:'11110100011000111110100011000111110',C:'01110100011000010000100001000101110',D:'11110100011000110001100011000111110',E:'11111100001000011110100001000011111',I:'01110001000010000100001000010001110',L:'10000100001000010000100001000011111',N:'10001110011010110011100011000110001',O:'01110100011000110001100011000101110',S:'01111100001000001110000010000111110',T:'11111001000010000100001000010000100',V:'10001100011000110001100010101000100','0':'01110100011001110101110011000101110','1':'00100011000010000100001000010001110','2':'01110100010000100010001000100011111','5':'11111100001111000001000011000101110','6':'00110010001000011110100011000101110','7':'11111000010001000100010000100001000','9':'01110100011000101111000010001001100'};
  function paint(c,lines){
    var cols=8*6+1,rows=3*9+1,w=c.clientWidth,r=Math.min(3,window.devicePixelRatio||1),p=w/cols;
    c.width=Math.round(w*r);c.height=Math.round(p*rows*r);
    var g=c.getContext('2d');g.scale(r,r);
    for(var y=0;y<rows;y++)for(var x=0;x<cols;x++){
      var li=Math.floor((y-1)/9),cy=(y-1)%9-1,t=lines[li]||'',sx=x-1-Math.floor((49-t.length*6)/2),ci=Math.floor(sx/6),cx=sx%6,ch=t.charAt(ci),on=false;
      if(y>0&&sx>=0&&ch&&F[ch]&&cy>=0&&cy<7&&cx<5)on=F[ch].charAt(cy*5+cx)==='1';
      g.beginPath();g.arc((x+.5)*p,(y+.5)*p,p*(on?.42:.2),0,7);g.fillStyle=on?'#FFB000':'rgba(255,176,0,.1)';g.fill()}
  }
  var bd=q('.board');
  if(bd){
    var cs=all('canvas',bd),scr=cs.map(function(c){return c.getAttribute('data-lines').split('|')}),k=0;
    var draw=function(){cs.forEach(function(c,i){if(c.clientWidth)paint(c,still?scr[i]:scr[k])})};
    if(still)bd.classList.add('still');
    draw();addEventListener('resize',draw);
    if(!still)setInterval(function(){k=(k+1)%2;draw()},3600);
  }

  var form=q('#quote-form');if(!form)return;
  var step=1,sec=q('#quote'),bar=q('.phonebar'),out=q('.say'),warn=q('.closing'),err=q('.err');
  function mode(){return q('[name=door]:checked',form).value}
  function val(n){var e=form.elements[n];return e?e.value:''}
  function read(){return {
    items:all('[data-item]',form).map(function(r){return {one:r.getAttribute('data-item'),n:+q('output',r).textContent}}),
    crew:form.elements.crew.checked,
    also:all('[name=also]:checked',form).map(function(e){return e.value}),
    other:val('other'),job:val('job'),date:val('date'),time:val('time'),fill:val('fill'),town:val('town'),start:val('start'),long:val('long')}}
  function line(){var r=read(),t=today();return mode()==='bid'?SR.sayBid(r,t):SR.sayRent(r,t)}
  function sync(){
    var m=mode();form.setAttribute('data-door',m);
    all('[data-only]',form).forEach(function(e){e.hidden=e.getAttribute('data-only')!==m});
    out.textContent=line()||'Your request so far: nothing added yet.';
    if(line()&&err.textContent.indexOf('Pick')===0)err.textContent='';
    warn.hidden=!(m==='bid'&&SR.closing(val('date'),today()));
  }
  function count(row,n){n=Math.max(0,Math.min(99,n));q('output',row).textContent=n;row.classList.toggle('on',n>0);q('.less',row).disabled=n===0;sync()}
  all('[data-item]',form).forEach(function(r){
    q('.less',r).addEventListener('click',function(){count(r,+q('output',r).textContent-1)});
    q('.more',r).addEventListener('click',function(){count(r,+q('output',r).textContent+1)});
  });
  function go(n,focus){step=n;form.setAttribute('data-step',n);err.textContent='';
    q('.stepno').textContent='Step '+n+' of 3';
    if(focus){sec.scrollIntoView({block:'start',behavior:'auto'});var h=q('.s'+n+' legend');h.setAttribute('tabindex','-1');h.focus({preventScroll:true})}}
  function phone(){return matchMedia('(max-width:820px)').matches}
  function fail(msg,el,n){if(phone()&&n!==step)go(n,true);err.textContent=msg;all('[aria-invalid]',form).forEach(function(e){e.removeAttribute('aria-invalid')});if(el){el.setAttribute('aria-invalid','true');el.focus()}return false}
  function check(n){
    var r=read(),e=form.elements,t=today();
    if(n>=1&&!line())return fail('Pick at least one thing you need.',q('.more',form),1);
    if(n>=2){
      if(mode()==='bid'){
        if(!r.job.trim())return fail('Add the contract number or the project name.',e.job,2);
        if(!r.date)return fail('Add the date the bid is due.',e.date,2);
        if(SR.passed(r.date,t))return fail('That bid date has gone by. Check the date.',e.date,2);
      }else{
        if(!r.town.trim())return fail('Add the town or county the job is in.',e.town,2);
        if(!r.start)return fail('Add the day you need it.',e.start,2);
        if(SR.passed(r.start,t))return fail('That start date has gone by. Check the date.',e.start,2);
      }}
    if(n>=3){
      if(!val('name').trim())return fail('Add your name so we know who to ask for.',e.name,3);
      if(val('cell').replace(/[^0-9]/g,'').length<10)return fail('Add a cell number with the area code.',e.cell,3);
    }
    err.textContent='';all('[aria-invalid]',form).forEach(function(x){x.removeAttribute('aria-invalid')});return true}
  q('.next').addEventListener('click',function(){if(check(step))go(step+1,true)});
  q('.back').addEventListener('click',function(){go(step-1,true)});
  form.addEventListener('input',function(e){if(e.target.hasAttribute('aria-invalid')){e.target.removeAttribute('aria-invalid');err.textContent=''}sync()});form.addEventListener('change',function(e){
    if(e.target.name==='list')q('.fname').textContent=e.target.files.length?e.target.files[0].name:'Attach the bid item list';
    sync()});
  form.addEventListener('submit',function(e){e.preventDefault();
    if(phone()&&step<3){if(check(step))go(step+1,true);return}
    if(!check(3))return;
    /* Preview: nothing leaves this page. Wire to the owner's own inbox at go-live. */
    try{sessionStorage.setItem('sr-request',line())}catch(x){}
    location.href=form.getAttribute('data-thanks')});
  function door(m){var r=q('[name=door][value='+m+']',form);r.checked=true;sync()}
  all('[data-door-to]').forEach(function(a){a.addEventListener('click',function(){
    door(a.getAttribute('data-door-to'));go(1);
    var it=a.getAttribute('data-add');if(it){var r=q('[data-item="'+it+'"]',form);if(+q('output',r).textContent===0)count(r,1)}})});
  if(bar&&'IntersectionObserver' in window)new IntersectionObserver(function(x){bar.classList.toggle('away',x[0].isIntersecting)},{rootMargin:'-35% 0px -35% 0px'}).observe(sec);
  go(1);all('[data-item]',form).forEach(function(r){count(r,0)});sync();
})();
