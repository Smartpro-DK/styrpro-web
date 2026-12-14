// Lille busmonitor på forsiden. Ingen rigtig bus, kun lidt liv på siden.
(function(){
  var rows = document.getElementById('rows');
  if(rows){
    var fake = [
      ['1.1.12','1/1/1','Køkken loft','Til'],
      ['1.1.40','3/2/7','Stue rumtemp.','21,4 °C'],
      ['1.1.12','1/1/1','Køkken loft','Fra'],
      ['1.2.3','2/1/4','Kontor gardin','Ned'],
      ['1.1.40','3/2/7','Stue rumtemp.','21,5 °C'],
      ['1.2.8','1/3/2','Gang PIR','Bevægelse'],
      ['1.1.21','1/2/5','Bad dæmp','35 %'],
      ['1.3.1','4/0/1','Elmåler effekt','2,31 kW'],
      ['1.1.40','3/1/2','Stue setpunkt','22,0 °C'],
      ['1.2.8','1/3/2','Gang PIR','Ingen'],
      ['1.1.30','0/0/1','Kaffemaskine','Tom (igen)'],
      ['1.3.9','5/0/1','Vind','4,8 m/s'],
      ['1.2.3','2/1/4','Kontor gardin','Stop'],
      ['1.1.21','1/2/5','Bad dæmp','0 %'],
      ['1.0.1','0/7/1','Dato/tid','Synkroniseret']
    ];
    var i = 0, start = Date.now();
    function t(){ var s=(Date.now()-start)/1000+8*3600+17*60; var h=Math.floor(s/3600)%24,m=Math.floor(s/60)%60,ss=Math.floor(s)%60; return [h,m,ss].map(function(n){return String(n).padStart(2,'0')}).join(':'); }
    window.addRow = function(src,ga,name,val,mine){
      var r=document.createElement('div'); r.className='row'+(mine?' mine':'');
      r.innerHTML='<span>'+t()+'</span><span class="ga">'+ga+'</span><span class="name">'+name+'</span><span class="val">'+val+'</span>';
      rows.insertBefore(r, rows.firstChild);
      while(rows.children.length>14) rows.removeChild(rows.lastChild);
    };
    for(var k=0;k<6;k++){ var f=fake[i++%fake.length]; addRow(f[0],f[1],f[2],f[3]); }
    var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    if(!reduce) setInterval(function(){ var f=fake[i++%fake.length]; addRow(f[0],f[1],f[2],f[3]); }, 1700);

    var sw=document.getElementById('sw'), lamp=document.getElementById('lamp'), dim=document.getElementById('dim');
    sw.addEventListener('click',function(){
      var on = sw.getAttribute('aria-pressed')!=='true';
      sw.setAttribute('aria-pressed', on);
      lamp.classList.toggle('on', on);
      lamp.style.opacity = on ? Math.max(.25, dim.value/100) : 1;
      addRow('1.1.250','1/1/9','Din test: Lys','Skriv '+(on?'1 (Til)':'0 (Fra)'),true);
    });
    dim.addEventListener('change',function(){
      var on = dim.value>0;
      sw.setAttribute('aria-pressed', on); lamp.classList.toggle('on', on);
      lamp.style.opacity = on ? Math.max(.25, dim.value/100) : 1;
      addRow('1.1.250','1/2/9','Din test: Dæmp','Skriv '+dim.value+' %',true);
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
