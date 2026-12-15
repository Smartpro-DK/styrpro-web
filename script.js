// Lille busmonitor på forsiden. Ingen rigtig bus, kun lidt liv på siden.
(function(){
  var rows = document.getElementById('rows');
  if(rows){
    // [afsender, mål, navn, værdi, hex, tjeneste]. Tom værdi = styretelegram (lilla som i appen).
    var fake = [
      ['1.1.12','1/1/1','Køkken loft','Til','01'],
      ['1.1.40','3/2/7','Stue rumtemp.','21,4 °C','0C 2E'],
      ['1.1.12','1/1/1','Køkken loft','Fra','00'],
      ['1.2.3','2/1/4','Kontor gardin','Ned','01'],
      ['1.1.40','3/2/7','Stue rumtemp.','21,5 °C','0C 33'],
      ['1.2.8','1/3/2','Gang PIR','Bevægelse','01'],
      ['1.1.21','1/2/5','Bad dæmp','35 %','59'],
      ['1.3.1','4/0/1','Elmåler effekt','2,31 kW','00 E7'],
      ['1.1.159','1.1.8','','','','DeviceDescriptor_Read [0]'],
      ['1.1.40','3/1/2','Stue setpunkt','22,0 °C','0C 4C'],
      ['1.2.8','1/3/2','Gang PIR','Ingen','00'],
      ['1.1.30','0/0/1','Kaffemaskine','Tom (igen)','00'],
      ['1.3.9','5/0/1','Vind','4,8 m/s','01 E0'],
      ['1.1.159','1.1.8','','','','T_Disconnect'],
      ['1.2.3','2/1/4','Kontor gardin','Stop','00'],
      ['1.1.21','1/2/5','Bad dæmp','0 %','00']
    ];
    var i = 0, start = Date.now(), count = 0, stamps = [];
    var cEl=document.getElementById('bmcount'), rEl=document.getElementById('bmrate');
    function pad(n,l){ return String(n).padStart(l||2,'0'); }
    function t(){ var ms=Date.now()-start+(16*3600+9*60+27)*1000; var s=Math.floor(ms/1000); return pad(Math.floor(s/3600)%24)+':'+pad(Math.floor(s/60)%60)+':'+pad(s%60)+'.'+pad(ms%1000,3); }
    function esc(x){ return String(x).replace(/[&<>]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;'}[c]}); }
    window.addRow = function(src,ga,name,val,hex,mine,svc){
      var r=document.createElement('div'); var ctl=!!svc;
      r.className='bm-row'+(mine?' mine':'')+(ctl?' ctl':'');
      r.innerHTML='<div class="l1"><span class="ar">'+(mine||ctl?'↗':'↙')+'</span><span class="tm">'+t()+'</span><b class="sv">'+esc(svc||'GroupValueWrite')+'</b>'+(ctl?'':'<b class="vl">'+esc(val)+'</b>')+'</div>'+
        '<div class="l2"><span>'+src+' → <b>'+ga+'</b> <em>'+esc(name)+'</em></span>'+(ctl?'':'<small>'+hex+'</small>')+'</div>';
      rows.insertBefore(r, rows.firstChild);
      while(rows.children.length>8) rows.removeChild(rows.lastChild);
      count++; var now=Date.now(); stamps.push(now); stamps=stamps.filter(function(x){return now-x<10000});
      if(cEl) cEl.textContent=count; if(rEl) rEl.textContent=(stamps.length/10).toFixed(1).replace('.',',');
    };
    function next(){ var f=fake[i++%fake.length]; addRow(f[0],f[1],f[2],f[3],f[4],false,f[5]); }
    for(var k=0;k<6;k++) next();
    var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    if(!reduce) setInterval(next, 1700);

  }

  // Prog-knappen i bunden. Alle der har idriftsat KNX, har trykket på den et par tusinde gange.
  var toast=document.getElementById('toast');
  function say(msg){ if(!toast) return; toast.textContent=msg; toast.classList.add('show'); clearTimeout(say.t); say.t=setTimeout(function(){toast.classList.remove('show')},3800); }
  var prog=document.getElementById('prog'), logoled=document.getElementById('logoled'), n=0;
  var lines=[
    'Programmeringstilstand aktiv. Venter på fysisk adresse.',
    'Stadig i programmeringstilstand. Husk at slukke den igen.',
    'Den røde lampe lyser stadig. Det gør den altid, når man er gået hjem.',
    'Okay. Vi slukker den for dig.'
  ];
  function toggle(){
    var on=!(prog||logoled).classList.contains(prog?'on':'prog');
    if(n>=3){ on=false; }
    if(prog) prog.classList.toggle('on',on);
    if(logoled) logoled.classList.toggle('prog',on);
    document.body.classList.toggle('progmode',on);
    say(on ? lines[Math.min(n,2)] : (n>=3?lines[3]:'Programmeringstilstand slået fra. Godt.'));
    if(on) n++; else if(n>=3) n=0;
  }
  if(prog) prog.addEventListener('click',toggle);
  if(logoled) logoled.addEventListener('click',toggle);

  // Testertilmelding: sendes til form.styrpro.dk, som sender os en mail.
  var ts=document.getElementById('tstart'); if(ts) ts.value=Date.now();
  var st=document.getElementById('formstatus'), q=location.search;
  if(st && /tilmelding=tak/.test(q)){ st.hidden=false; st.innerHTML='<b>Tak for tilmeldingen.</b> Sådan kommer du i gang:<ol style="margin:8px 0 6px;padding-left:22px"><li>Hent <a href="https://apps.apple.com/dk/app/testflight/id899247664">TestFlight</a> fra App Store.</li><li>Åbn <a href="https://testflight.apple.com/join/hq24UJw7">testflight.apple.com/join/hq24UJw7</a> på din iPhone eller iPad.</li></ol>Linket er også sendt til dig på mail. Står der, at testen ikke tager imod testere endnu, så venter vi stadig på Apples godkendelse. Prøv igen om et par dage.'; }
  if(st && /tilmelding=fejl/.test(q)){ st.hidden=false; st.textContent='Tilmeldingen gik ikke igennem. Tjek navn og mail, eller skriv til support@styrpro.dk.'; }
  // Idé-formular under værktøjskassen
  var io=document.getElementById('ideopen'), ifm=document.getElementById('ideform'), ist=document.getElementById('idestatus');
  [].forEach.call(document.querySelectorAll('.tnow'),function(e){e.value=Date.now()});
  if(io&&ifm) io.addEventListener('click',function(e){ e.preventDefault(); ifm.hidden=false; if(ist) ist.hidden=true; var n=document.getElementById('i-note'); if(n) n.focus(); });
  if(ist && /ide=tak/.test(q)){ ist.hidden=false; ist.textContent='Tak. Din besked er sendt til os.'; }
  if(ist && /ide=fejl/.test(q)){ ist.hidden=false; ist.textContent='Beskeden gik ikke igennem. Skriv lidt tekst i feltet og prøv igen, eller skriv til support@styrpro.dk.'; if(ifm) ifm.hidden=false; }
})();

// Version 2: bus i baggrunden, fast telefon, tilt, elpris, rum og ind-animationer.
(function(){
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var top=document.getElementById('top');
  if(top && !document.body.classList.contains('sub-page')){
    var onS=function(){ top.classList.toggle('solid', scrollY>40); }; onS(); addEventListener('scroll',onS,{passive:true});
  }
  // Buslinjer med telegrammer, der løber
  var c=document.getElementById('bus');
  if(c && c.getContext){
    var x=c.getContext('2d'), W,H,lines=[],dots=[],dpr=Math.min(2,window.devicePixelRatio||1);
    function size(){ W=c.clientWidth; H=c.clientHeight; c.width=W*dpr; c.height=H*dpr; x.setTransform(dpr,0,0,dpr,0,0);
      lines=[]; var n=Math.max(5,Math.round(H/110)); for(var i=0;i<n;i++){ var y=(i+.5)*H/n; var pts=[[0,y]],cx=0; while(cx<W){ cx+=120+Math.random()*260; var ny=y+(Math.random()<.35?(Math.random()<.5?-1:1)*H/n*.5:0); pts.push([cx,pts[pts.length-1][1]]); pts.push([cx,ny]); y=ny; } lines.push(pts);} }
    function len(p){ var L=0; for(var i=1;i<p.length;i++) L+=Math.abs(p[i][0]-p[i-1][0])+Math.abs(p[i][1]-p[i-1][1]); return L; }
    function at(p,d){ for(var i=1;i<p.length;i++){ var s=Math.abs(p[i][0]-p[i-1][0])+Math.abs(p[i][1]-p[i-1][1]); if(d<=s){ var t=s?d/s:0; return [p[i-1][0]+(p[i][0]-p[i-1][0])*t,p[i-1][1]+(p[i][1]-p[i-1][1])*t]; } d-=s; } return p[p.length-1]; }
    function spawn(){ var l=lines[Math.floor(Math.random()*lines.length)]; dots.push({l:l,d:0,L:len(l),v:2+Math.random()*3,c:Math.random()<.75?'242,169,59':(Math.random()<.5?'74,143,231':'176,110,224')}); }
    function draw(){ x.clearRect(0,0,W,H); x.lineWidth=1; x.strokeStyle='rgba(255,255,255,.055)';
      lines.forEach(function(p){ x.beginPath(); x.moveTo(p[0][0],p[0][1]); for(var i=1;i<p.length;i++) x.lineTo(p[i][0],p[i][1]); x.stroke(); });
      dots=dots.filter(function(o){ o.d+=o.v; if(o.d>o.L) return false; for(var k=0;k<14;k++){ var q=at(o.l,Math.max(0,o.d-k*4)); x.fillStyle='rgba('+o.c+','+(0.9-k*0.06)+')'; x.beginPath(); x.arc(q[0],q[1],k?1.6:2.6,0,7); x.fill(); } return true; });
      if(Math.random()<.06 && dots.length<14) spawn();
      if(!reduce) requestAnimationFrame(draw); }
    window._busBurst=function(){ for(var j=0;j<5;j++) spawn(); if(reduce) draw(); };
    size(); addEventListener('resize',size); for(var i=0;i<4;i++){ spawn(); dots[i].d=Math.random()*dots[i].L; } draw();
  }
  // Tilt på hero-scenen
  var st=document.getElementById('stage'), tl=document.getElementById('tilt');
  if(st && tl && !reduce && matchMedia('(pointer:fine)').matches){
    var hero=st.closest('.hero')||st; function cl(v){ return Math.max(-1,Math.min(1,v)); }
    hero.addEventListener('mousemove',function(e){ var r=st.getBoundingClientRect(); if(!r.width||!r.height) return; var dx=cl((e.clientX-(r.left+r.width/2))/(r.width/2)), dy=cl((e.clientY-(r.top+r.height/2))/(r.height/2)); tl.style.transform='rotateY('+(dx*6).toFixed(2)+'deg) rotateX('+(-dy*4).toFixed(2)+'deg)'; });
    hero.addEventListener('mouseleave',function(){ tl.style.transform=''; });
  }
  // Fast telefon, der skifter skærm med trinnene
  var steps=document.querySelectorAll('#steps li'), scr=document.querySelectorAll('#screens .ip-scr');
  if(steps.length){
    var pin=document.querySelector('.pin'), cur=-1;
    function pick(){ var mid=innerHeight/2, best=0, bd=1e9;
      steps.forEach(function(l,i){ var r=l.getBoundingClientRect(), h=l.querySelector('h3').getBoundingClientRect(); var c=(h.top+r.bottom)/2; var d=Math.abs(c-mid); if(r.top<mid && r.bottom>mid) d=0; if(d<bd){bd=d;best=i;} });
      if(best!==cur){ cur=best; steps.forEach(function(l,i){ l.classList.toggle('on',i===best); }); scr.forEach(function(x,i){ x.classList.toggle('on',i===+steps[best].getAttribute('data-s')); }); } }
    function fit(){ if(!pin) return; var sc=Math.min(1,(innerHeight-100)/620); pin.style.setProperty('--ps',sc.toFixed(3)); pin.style.top=Math.max(76,(innerHeight-620*sc)/2)+'px'; }
    addEventListener('scroll',pick,{passive:true}); addEventListener('resize',function(){ fit(); pick(); }); fit(); pick();
  }
  // Ind-animationer
  var rv=document.querySelectorAll('.rv');
  if('IntersectionObserver' in window && !reduce){ var io2=new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io2.unobserve(e.target);} }); },{threshold:.12}); rv.forEach(function(r){ io2.observe(r); }); }
  else rv.forEach(function(r){ r.classList.add('in'); });
  // Elpris i kvarterer, opdigtet men med en realistisk dagskurve
  var bars=document.getElementById('bars');
  if(bars){
    var h=new Date().getHours(), p=[], i;
    for(i=0;i<24;i++){ var v=1.7+0.3*Math.sin((i-4)/24*6.28)+ (i>=7&&i<=9?0.9:0)+(i>=17&&i<=20?1.4:0)-(i>=1&&i<=4?0.55:0)+Math.random()*0.15; p.push(Math.max(.25,v)); }
    var best=0,bs=99; for(i=0;i<22;i++){ var s=p[i]+p[i+1]+p[i+2]; if(s<bs){bs=s;best=i;} }
    var mx=Math.max.apply(null,p);
    p.forEach(function(v,i){ var b=document.createElement('i'); b.style.height=(v/mx*100)+'%'; if(i>=best&&i<best+3) b.className='c'; if(i===h) b.className='now'; bars.appendChild(b); });
    var ch=document.getElementById('cheap'); if(ch) ch.textContent='Billigste 3 timer: '+String(best).padStart(2,'0')+'-'+String(best+3).padStart(2,'0')+', i snit '+(bs/3).toFixed(2).replace('.',',')+' kr./kWh';
    var g=document.getElementById('greet'); if(g) g.textContent=h<5?'God nat':h<10?'Godmorgen':h<12?'God formiddag':h<18?'God eftermiddag':'God aften';
  }
  var tiles=document.getElementById('tiles');
  var toastEl=document.getElementById('toast');
  function vsay(m){ if(!toastEl) return; toastEl.textContent=m; toastEl.classList.add('show'); clearTimeout(vsay.t); vsay.t=setTimeout(function(){toastEl.classList.remove('show')},2600); }
  if(tiles) tiles.addEventListener('click',function(e){
    var t=e.target.closest('div'); if(!t||t.parentNode!==tiles) return;
    var on=t.classList.toggle('lit'), navn=t.querySelector('b').textContent, sm=t.querySelector('small');
    if(t.dataset.t){ sm.textContent=on?'22,4 °C · varmer':'22,4 °C'; vsay(navn+': gulvvarme '+(on?'til':'fra')); }
    else { var n=t.dataset.n; sm.textContent=n+' lys'+(on?' · tændt':''); vsay(navn+': lys '+(on?'tændt':'slukket')); }
    if(window._busBurst) window._busBurst();
  });
  var pills=document.getElementById('pills');
  if(pills&&tiles) pills.addEventListener('click',function(e){
    var p=e.target.closest('span'); if(!p) return;
    [].forEach.call(pills.children,function(x){x.classList.toggle('on',x===p)});
    var f=p.dataset.f, i=0;
    [].forEach.call(tiles.children,function(t){ var vis=f?t.dataset.f===f:i<4; t.hidden=!vis; i++; });
  });
  // Den store værdi i bentoen skifter
  var bv=document.getElementById('bigval');
  if(bv && !reduce){ var vals=['21,5 °C','35 %','2,31 kW','Til','4,8 m/s','412 lux','Tom (igen)'],k=0; setInterval(function(){ bv.textContent=vals[++k%vals.length]; },2200); }
})();

// ===== Vildere: opstart, hex-afkodning, lys, klik på bussen, tal og kæmpe bånd =====
(function(){
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var HEX='0123456789ABCDEF';
  // Overskrifter starter som bytes og afkodes til dansk
  function decode(el){
    if(el._dec) return; el._dec=1;
    var nodes=[], w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT,null,false), n;
    while((n=w.nextNode())) if(n.nodeValue.trim()) nodes.push({n:n,t:n.nodeValue});
    var total=0; nodes.forEach(function(o){ o.o=total; total+=o.t.length; });
    var t0=performance.now(), dur=Math.min(1400,500+total*18);
    function f(now){
      var p=(now-t0)/dur, done=Math.floor(p*total*1.15);
      nodes.forEach(function(o){ var s=''; for(var i=0;i<o.t.length;i++){ var c=o.t[i]; s+= (o.o+i<done||c===' '||c==='\n')?c:HEX[Math.random()*16|0]; } o.n.nodeValue=s; });
      if(p<1) requestAnimationFrame(f); else nodes.forEach(function(o){ o.n.nodeValue=o.t; });
    }
    requestAnimationFrame(f);
  }
  var decs=document.querySelectorAll('[data-dec]');
  window._decodeH1=function(){ var h=document.querySelector('h1[data-dec]'); if(h&&!reduce) decode(h); };
  if(!reduce && 'IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting && e.target.tagName!=='H1'){ decode(e.target); io.unobserve(e.target);} }); },{threshold:.4});
    decs.forEach(function(d){ io.observe(d); });
  }
  // Opstart som en idriftsættelse
  var boot=document.getElementById('boot'), html=document.documentElement;
  if(boot && /\bboot\b/.test(html.className)){
    var log=document.getElementById('blog'), btn=boot.querySelector('.bbtn');
    var L=[['> Søger efter IP-routere',' ...'],['  <i>1.1.0</i>  IP-router Tavle 1  192.168.0.14  <b>3 ledige</b>',''],['> Tunnel til 192.168.0.14:3671 som 1.1.159',' ... <b>OK</b>'],['> Importerer projekt.knxproj',' ... <b>408 GA</b>'],['> Programmeringstilstand',' ... <b>slukket. Godt.</b>']];
    var ended=false, shown=-1, t0=performance.now(), T=[250,600,950,1300,1650], END=2150;
    function end(){ if(ended) return; ended=true; try{sessionStorage.setItem('sb','1')}catch(e){} btn.classList.add('off'); boot.classList.add('out'); setTimeout(function(){ html.className=html.className.replace(/\bboot\b/,''); if(boot.parentNode) boot.parentNode.removeChild(boot); window._decodeH1(); },650); }
    function tick(){ if(ended) return; var el=performance.now()-t0, n=0; while(n<T.length && el>=T[n]) n++;
      if(n-1>shown){ shown=n-1; var out=''; for(var j=0;j<=shown;j++) out+=L[j][0]+L[j][1]+'\n'; log.innerHTML=out; if(shown===L.length-1) btn.classList.add('off'); }
      if(el>=END) end(); }
    boot.addEventListener('click',end);
    var iv=setInterval(function(){ tick(); if(ended) clearInterval(iv); },60);
    (function raf(){ tick(); if(!ended) requestAnimationFrame(raf); })();
    setTimeout(end,END+200);
  } else window._decodeH1();
  // Lys der følger musen, og lys i kortene
  if(!reduce && matchMedia('(pointer:fine)').matches && !document.body.classList.contains('sub-page')){
    var sp=document.createElement('div'); sp.id='spot'; document.body.appendChild(sp);
    var mx=0,my=0,ax=0,ay=0; addEventListener('mousemove',function(e){ mx=e.clientX; my=e.clientY; sp.style.opacity=1; },{passive:true});
    (function loop(){ ax+=(mx-ax)*.12; ay+=(my-ay)*.12; sp.style.transform='translate('+ax+'px,'+ay+'px)'; requestAnimationFrame(loop); })();
    document.querySelectorAll('.tile').forEach(function(t){ t.addEventListener('mousemove',function(e){ var r=t.getBoundingClientRect(); t.style.setProperty('--mx',(e.clientX-r.left)+'px'); t.style.setProperty('--my',(e.clientY-r.top)+'px'); }); });
  }
  // Klik på bussen sender et telegram
  var hero=document.querySelector('.hero');
  if(hero){
    var gas=[['1/1/9','Stue loft','Til','01'],['3/2/7','Stue rumtemp.','21,5 °C','0C 33'],['1/2/5','Bad dæmp','35 %','59'],['2/1/4','Kontor gardin','Ned','01'],['0/0/1','Kaffemaskine','Tom (igen)','00'],['4/0/1','Elmåler','2,31 kW','00 E7']], gi=0;
    hero.addEventListener('click',function(e){
      if(e.target.closest('a,button,.stage')) return;
      var r=hero.getBoundingClientRect(), x=e.clientX-r.left, y=e.clientY-r.top, g=gas[gi++%gas.length];
      var ring=document.createElement('div'); ring.className='ring'; ring.style.left=x+'px'; ring.style.top=y+'px'; hero.appendChild(ring);
      var b=document.createElement('div'); b.className='blip'; b.style.left=x+'px'; b.style.top=(y-30)+'px'; b.innerHTML='GroupValueWrite <b>'+g[0]+'</b> '+g[2]; hero.appendChild(b);
      setTimeout(function(){ ring.remove(); b.remove(); },1700);
      if(window._busBurst) window._busBurst();
      if(window.addRow) window.addRow('1.1.250',g[0],g[1],g[2],g[3],true);
    });
  }
  // Tal der tæller op
  var nums=document.querySelectorAll('.snum b[data-to]');
  if('IntersectionObserver' in window){
    var io3=new IntersectionObserver(function(es){ es.forEach(function(e){ if(!e.isIntersecting) return; io3.unobserve(e.target); var el=e.target, to=+el.getAttribute('data-to'), t0=performance.now();
      if(to===0){ var v=9; var iv=setInterval(function(){ el.textContent=v; if(v--<=0) clearInterval(iv); },90); return; }
      (function f(now){ var p=Math.min(1,(now-t0)/1400); el.textContent=Math.round(to*(1-Math.pow(1-p,3))); if(p<1) requestAnimationFrame(f); })(t0); }); },{threshold:.5});
    nums.forEach(function(n){ io3.observe(n); });
  } else nums.forEach(function(n){ n.textContent=n.getAttribute('data-to'); });
  // Kæmpe bånd følger scroll
  var mega=document.getElementById('mega');
  if(mega && !reduce){ var mf=function(){ var r=mega.getBoundingClientRect(); if(r.bottom<0||r.top>innerHeight) return; mega.style.transform='translateX('+(-(innerHeight-r.top)*0.7)+'px)'; }; addEventListener('scroll',mf,{passive:true}); mf(); }
})();
