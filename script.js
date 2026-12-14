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
      while(rows.children.length>9) rows.removeChild(rows.lastChild);
      count++; var now=Date.now(); stamps.push(now); stamps=stamps.filter(function(x){return now-x<10000});
      if(cEl) cEl.textContent=count; if(rEl) rEl.textContent=(stamps.length/10).toFixed(1).replace('.',',');
    };
    function next(){ var f=fake[i++%fake.length]; addRow(f[0],f[1],f[2],f[3],f[4],false,f[5]); }
    for(var k=0;k<6;k++) next();
    var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    if(!reduce) setInterval(next, 1700);

    var sw=document.getElementById('sw'), lamp=document.getElementById('lamp'), dim=document.getElementById('dim');
    sw.addEventListener('click',function(){
      var on = sw.getAttribute('aria-pressed')!=='true';
      sw.setAttribute('aria-pressed', on);
      lamp.classList.toggle('on', on);
      lamp.style.opacity = on ? Math.max(.25, dim.value/100) : 1;
      addRow('1.1.250','1/1/9','Din test: Lys',on?'Til':'Fra',on?'01':'00',true);
    });
    dim.addEventListener('change',function(){
      var on = dim.value>0;
      sw.setAttribute('aria-pressed', on); lamp.classList.toggle('on', on);
      lamp.style.opacity = on ? Math.max(.25, dim.value/100) : 1;
      addRow('1.1.250','1/2/9','Din test: Dæmp',dim.value+' %',('0'+Math.round(dim.value*2.55).toString(16).toUpperCase()).slice(-2),true);
    });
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
})();
