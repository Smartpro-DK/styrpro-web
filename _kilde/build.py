import os, sys
OUT = sys.argv[1]
V = '9'  # hæv ved ændring i style.css/script.js, så browsere henter den nye
def head(title, desc, cur):
    def a(href, label, key, cls=''):
        c = ' aria-current="page"' if key==cur else ''
        cl = f' class="{cls}"' if cls else ''
        return f'<a href="{href}"{c}{cl}>{label}</a>'
    return f'''<!DOCTYPE html>
<html lang="da">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Hjemmeside for StyrPro, en kommende iPhone- og iPad-app til idriftsættelse og test af KNX-anlæg. Mørk forside med en lille animeret busmonitor og en lampe man kan tænde, funktionsoversigt, testertilmelding, vejledning, support og privatlivspolitik.">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0f1720">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css?v={V}">
</head>
<body>
<header class="top"><div class="wrap">
<span class="logo"><button class="led" id="logoled" type="button" title="Prog-LED. Prøv at trykke." aria-label="Prog-LED"></button><a href="./">StyrPro</a></span>
<nav>{a('./#funktioner','Funktioner','fun','hide-s')}{a('vejledning.html','Vejledning','vej')}{a('support.html','Support','sup')}{a('./#tester','Bliv tester','test')}</nav>
</div></header>
'''
FOOT = '''<footer><div class="wrap">
<div>StyrPro er udviklet af <a href="https://smartpro.dk">SmartPro ApS</a>, Herfølge. CVR 42953466.<br>
<a href="support.html">Support</a> · <a href="privatliv.html">Privatlivspolitik</a> · <a href="mailto:support@styrpro.dk">support@styrpro.dk</a>
<div class="legal">KNX er et registreret varemærke tilhørende KNX Association. StyrPro er ikke tilknyttet eller godkendt af KNX Association. ETS er et produkt fra KNX Association. Gira og Gira S1 er varemærker tilhørende Gira Giersiepen GmbH &amp; Co. KG. iPhone og iPad er varemærker tilhørende Apple Inc.</div></div>
<button class="prog" id="prog" type="button" title="Tryk på prog-knappen" aria-label="Prog-knap"><span class="pled"></span>PROG</button>
</div></footer>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script src="script.js?v=__V__"></script>
</body></html>
'''
def write(name, title, desc, cur, body):
    with open(os.path.join(OUT,name),'w',encoding='utf-8') as f:
        f.write(head(title,desc,cur)+body+FOOT.replace('__V__',V))

INDEX = '''
<section class="hero"><div class="wrap">
<div>
<span class="tag">Kommer snart til iPhone og iPad</span>
<h1>KNX-styring og idriftsættelse i lommen.</h1>
<p class="lead">StyrPro er lavet til os, der idriftsætter, fejlfinder og afleverer KNX-anlæg. StyrPro finder selv IP-routeren, henter dit ETS-projekt og lader dig teste gruppeadresserne rum for rum. Du holder øje med bussen undervejs, og når du går, får kunden en testprotokol som PDF.</p>
<a class="btn primary" href="#tester">Bliv tester</a><a class="btn ghost" href="#funktioner">Se hvad den kan</a>
</div>
<div class="hero-demo">
<div class="iphone" aria-label="Busmonitor i StyrPro, demo">
<div class="ip-scr white">
<div class="ip-sb"><b>08.17</b><i></i></div>
<div class="ip-tools"><span class="pause">❚❚</span><span>···</span></div>
<div class="ip-big">Busmonitor</div>
<div class="bm" id="rows" aria-hidden="true"></div>
<div class="bm-foot"><i></i><span id="bmcount">0</span> telegrammer · <span id="bmrate">0,0</span> tlg/s</div>
<div class="ip-tabs"><span class=""><svg viewBox="0 0 24 24"><path d="M3 11 12 3l9 8v10h-6v-6H9v6H3z"/></svg>Oversigt</span><span class=""><svg viewBox="0 0 24 24"><circle cx="5" cy="6" r="2"/><circle cx="5" cy="17" r="2"/><path d="M10 6h11M10 17h11"/></svg>GA-test</span><span class="on"><svg viewBox="0 0 24 24"><path d="M2 13h4l3-8 4 15 3-9 2 2h4"/></svg>Busmonitor</span><span class=""><svg viewBox="0 0 24 24"><rect x="6" y="6" width="12" height="12" rx="1"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/></svg>Enheder</span><span class=""><svg viewBox="0 0 24 24"><path d="M6 2h8l5 5v15H6z"/><path d="M9 13h7M9 17h7"/></svg>Protokol</span></div>
</div></div>
<div class="controls">
<span>Prøv selv:</span>
<label><button class="switch" id="sw" type="button" aria-pressed="false" aria-label="Lys til/fra"></button> 1/1/9</label>
<label>Dæmp <input type="range" id="dim" min="0" max="100" value="70" aria-label="Dæmpning"></label>
<div class="lamp" id="lamp" aria-hidden="true"></div>
</div>
<p class="demo-note">Demo. Ingen rigtig bus, bare os.</p>
</div>
</div></section>

<section id="funktioner"><div class="wrap">
<h2>Det, du har brug for på pladsen</h2>
<p class="sub">Første version dækker det, vi selv står og mangler, når anlægget skal sættes i drift. Resten kommer, når det første virker ordentligt.</p>
<div class="grid">
<div class="card"><span class="ico">.knxproj</span><h3>ETS-import</h3><p>Gruppeadresser, rum, enheder og datapunkttyper fra ETS6 og ETS5, også projekter med adgangskode. Det sidste projekt åbner af sig selv næste gang.</p></div>
<div class="card"><span class="ico">3671</span><h3>Finder IP-routeren selv</h3><p>Søger på nettet ligesom Busforbindelser i ETS, også efter Gira X1 og S1. Hvert projekt husker sin IP-router, og appen forbinder selv, når den er inden for rækkevidde.</p></div>
<div class="card"><span class="ico">1/1/1</span><h3>Test af gruppeadresser</h3><p>Send og læs og tjek statusadressen bagefter. Marker hver adresse som godkendt, virker ikke eller opfølgning, skriv en note, og filtrér på det, du mangler.</p></div>
<div class="card"><span class="ico">L_Data.ind</span><h3>Busmonitor</h3><p>Telegrammerne live med navne fra projektet og værdien afkodet med enhed, fx 21,5 °C i stedet for 0C 33. Eksport som CSV eller ETS-XML.</p></div>
<div class="card"><span class="ico">PROG</span><h3>Enheder og linjescan</h3><p>Find enheder i programmeringstilstand, slå den fra og se, om den faktisk gik ud. Genstart, master reset og linjescan, der ved, at sovende RF-enheder ikke svarer.</p></div>
<div class="card"><span class="ico">PDF</span><h3>Testprotokol</h3><p>Protokol som PDF med jeres logo, anlæg, sagsnummer og resultat pr. adresse med noter. Plads til underskrift fra integrator og kunde.</p></div>
<div class="card"><span class="ico">iPad</span><h3>iPhone og iPad</h3><p>På iPad står forbindelse og projekt side om side. På telefonen kan det hele klares med én hånd, så den anden er fri til skruetrækkeren.</p></div>
<div class="card"><span class="ico">Demo</span><h3>Demohus</h3><p>En simuleret IP-router med enheder, så du kan prøve det hele i sofaen uden at forstyrre nogen kunder.</p></div>
<div class="card"><span class="ico">Fejl</span><h3>Rapportér fejl</h3><p>Send en fejlrapport direkte fra appen. Version, forbindelse og de sidste 200 telegrammer kommer med, så vi kan se, hvad der skete.</p></div>
</div>
<div class="grid" style="margin-top:18px">
<div class="card later"><span class="ico">Senere</span><h3>KNX Secure</h3><p>Understøttelse af Secure-tunneling kommer i en senere version.</p></div>
<div class="card later"><span class="ico">Senere</span><h3>Slutbrugerdel</h3><p>Integratoren sender en profil til kunden, som så kan betjene rummene fra telefonen.</p></div>
<div class="card later"><span class="ico">Senere</span><h3>Flere sprog</h3><p>Dansk først. Engelsk derefter, og svensk og norsk når der er brug for det.</p></div>
</div>
</div></section>

<section class="shots" id="skaermbilleder"><div class="wrap">
<h2>Sådan ser den ud</h2>
<p class="sub">Tegnet efter appen, som den ser ud i testversionen lige nu. Rigtige skærmbilleder kommer, når designet har sat sig. Appen er stadig lidt i programmeringstilstand.</p>
<div class="phones">

<figure><div class="iphone"><div class="ip-scr">
<div class="ip-sb"><b>16.10</b><i></i></div>
<div class="ip-head"><div class="ip-logo"><i></i></div><div><b>StyrPro</b><small>KNX-styring og idriftsættelse</small></div></div>
<div class="ip-card">
<div class="ip-ct"><span class="ic">◎</span>Forbindelse<span class="pill">Offline</span></div>
<div class="ip-h">Klar til at forbinde</div>
<p class="ip-p">Tryk for at forbinde til den IP-router, du brugte sidst, eller søg efter en anden.</p>
<div class="ip-btn">⌁ Forbind til 192.168.0.14</div>
<div class="ip-btn soft">((·)) Søg efter IP-routere</div>
<div class="ip-found"><small>Fundet på netværket</small>
<div><i></i><span><b>IP-router Tavle 1</b><em>I projektet</em><code>192.168.0.14 · 1.1.0</code><u>tunneling · routing</u></span><s>✓</s></div>
<div><i></i><span><b>Gira X1</b><code>192.168.0.136 · 1.1.250</code><u>tunneling</u></span></div>
<div><i></i><span><b>Gira S1</b><code>192.168.0.138 · 1.1.11</code><u>tunneling</u></span></div>
</div>
</div>
<div class="ip-tabs"><span class="on"><svg viewBox="0 0 24 24"><path d="M3 11 12 3l9 8v10h-6v-6H9v6H3z"/></svg>Oversigt</span><span class=""><svg viewBox="0 0 24 24"><circle cx="5" cy="6" r="2"/><circle cx="5" cy="17" r="2"/><path d="M10 6h11M10 17h11"/></svg>GA-test</span><span class=""><svg viewBox="0 0 24 24"><path d="M2 13h4l3-8 4 15 3-9 2 2h4"/></svg>Busmonitor</span><span class=""><svg viewBox="0 0 24 24"><rect x="6" y="6" width="12" height="12" rx="1"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/></svg>Enheder</span><span class=""><svg viewBox="0 0 24 24"><path d="M6 2h8l5 5v15H6z"/><path d="M9 13h7M9 17h7"/></svg>Protokol</span></div>
</div></div><figcaption>Forsiden finder IP-routeren og husker den til næste gang</figcaption></figure>

<figure><div class="iphone"><div class="ip-scr">
<div class="ip-sb"><b>16.13</b><i></i></div>
<div class="ip-nav"><span class="back">‹</span><div><b>1/1/1</b><small>12 af 408</small></div></div>
<div class="ip-card">
<div class="ip-ga">1/1/1</div>
<div class="ip-name">Køkken loft</div>
<small class="ip-path">Lys › Stueetage</small>
<div class="ip-kv"><span>Datapunkttype</span><span>1.001</span></div>
</div>
<div class="ip-lbl">Læs</div>
<div class="ip-card"><div class="ip-link">⊙ Send læseanmodning</div></div>
<div class="ip-lbl">Skriv</div>
<div class="ip-card"><div class="ip-chips"><span>Til</span><span>Fra</span></div><div class="ip-kv"><span>Status 1/4/1</span><span>Til</span></div></div>
<div class="ip-card"><div class="ip-tog"><span class="ic">✪</span>Funktion kontrolleret og godkendt<i class="on"></i></div></div>
<div class="ip-bottom"><span class="nav">‹</span><span class="go">✓ Godkend og næste</span><span class="nav a">›</span></div>
<div class="ip-tabs"><span class=""><svg viewBox="0 0 24 24"><path d="M3 11 12 3l9 8v10h-6v-6H9v6H3z"/></svg>Oversigt</span><span class="on"><svg viewBox="0 0 24 24"><circle cx="5" cy="6" r="2"/><circle cx="5" cy="17" r="2"/><path d="M10 6h11M10 17h11"/></svg>GA-test</span><span class=""><svg viewBox="0 0 24 24"><path d="M2 13h4l3-8 4 15 3-9 2 2h4"/></svg>Busmonitor</span><span class=""><svg viewBox="0 0 24 24"><rect x="6" y="6" width="12" height="12" rx="1"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/></svg>Enheder</span><span class=""><svg viewBox="0 0 24 24"><path d="M6 2h8l5 5v15H6z"/><path d="M9 13h7M9 17h7"/></svg>Protokol</span></div>
</div></div><figcaption>Én adresse ad gangen, og videre til den næste</figcaption></figure>

<figure><div class="iphone"><div class="ip-scr">
<div class="ip-sb"><b>16.47</b><i></i></div>
<div class="ip-nav"><span class="back">‹</span><div><b>Rapportér fejl</b></div></div>
<div class="ip-lbl">Beskrivelse</div>
<div class="ip-card"><p class="ip-txt">Kaffemaskinen på 0/0/1 melder tom igen. Kan StyrPro ikke også fylde den op?</p></div>
<div class="ip-lbl">Sendes med</div>
<div class="ip-card"><div class="ip-tog">Vedhæft de sidste 200 telegrammer<i class="on"></i></div>
<pre class="ip-pre">StyrPro 0.1.0 (17.1)
iPhone, iOS 26
Projekt: Demohus (16 GA, 5 enheder)
Forbindelse: Tunnel (UDP) til
192.168.0.14:3671 som 1.1.159</pre></div>
<p class="ip-fine">ETS-projektet og adgangskoder sendes ikke med.</p>
<div class="ip-btn">Send rapport</div>
<div class="ip-tabs"><span class=""><svg viewBox="0 0 24 24"><path d="M3 11 12 3l9 8v10h-6v-6H9v6H3z"/></svg>Oversigt</span><span class=""><svg viewBox="0 0 24 24"><circle cx="5" cy="6" r="2"/><circle cx="5" cy="17" r="2"/><path d="M10 6h11M10 17h11"/></svg>GA-test</span><span class=""><svg viewBox="0 0 24 24"><path d="M2 13h4l3-8 4 15 3-9 2 2h4"/></svg>Busmonitor</span><span class=""><svg viewBox="0 0 24 24"><rect x="6" y="6" width="12" height="12" rx="1"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/></svg>Enheder</span><span class=""><svg viewBox="0 0 24 24"><path d="M6 2h8l5 5v15H6z"/><path d="M9 13h7M9 17h7"/></svg>Protokol</span></div>
</div></div><figcaption>Fejl og forslag direkte fra appen</figcaption></figure>

</div>
</div></section>

<section class="dark" id="tester"><div class="wrap two">
<div>
<h2>Bliv tester</h2>
<p class="sub">Inden StyrPro kommer i App Store, skal den testes af folk, der arbejder med KNX til daglig. Testen foregår via Apples TestFlight. Der er en version klar nu, og nye versioner kommer automatisk i TestFlight.</p>
<ol class="steps">
<li>Udfyld formularen og tryk Tilmeld. Du får linket til testversionen med det samme, både på siden og på mail.</li>
<li>Hent Apples app TestFlight fra App Store, og åbn linket på din iPhone eller iPad.</li>
<li>Brug appen på en rigtig opgave, og fortæl os, hvad der driller.</li>
</ol>
</div>
<form id="testform" class="card" style="color:var(--text)" method="post" action="https://form.styrpro.dk/tilmeld.php">
<div id="formstatus" class="note" role="status" hidden></div>
<p style="margin-top:0"><label>Navn<br><input name="navn" required style="width:100%;padding:10px;border:1px solid #ccc;border-radius:8px;font:inherit"></label></p>
<p><label>Mail<br><input name="mail" type="email" required autocomplete="email" style="width:100%;padding:10px;border:1px solid #ccc;border-radius:8px;font:inherit"></label></p>
<p><label>Firma<br><input name="firma" style="width:100%;padding:10px;border:1px solid #ccc;border-radius:8px;font:inherit"></label></p>
<p><label>Enhed<br><select name="enhed" style="width:100%;padding:10px;border:1px solid #ccc;border-radius:8px;font:inherit"><option>iPhone</option><option>iPad</option><option>Begge</option></select></label></p>
<p><label>IP-router eller IP-interface (fabrikat og model)<br><input name="gateway" style="width:100%;padding:10px;border:1px solid #ccc;border-radius:8px;font:inherit"></label></p>
<p><label>ETS-version<br><select name="ets" style="width:100%;padding:10px;border:1px solid #ccc;border-radius:8px;font:inherit"><option>ETS6</option><option>ETS5</option><option>Begge</option><option>Andet / ingen</option></select></label></p>
<p><label>Andet, vi skal vide<br><textarea name="note" rows="3" style="width:100%;padding:10px;border:1px solid #ccc;border-radius:8px;font:inherit"></textarea></label></p>
<p style="position:absolute;left:-9999px" aria-hidden="true"><label>Hjemmeside<input name="hjemmeside" tabindex="-1" autocomplete="off"></label></p>
<input type="hidden" name="t" id="tstart">
<button class="btn primary" type="submit">Tilmeld mig som tester</button>
<p style="font-size:13px;color:var(--muted);margin-bottom:0">Oplysningerne bliver sendt til os som en mail og bliver ikke gemt på siden. Læs mere i <a href="privatliv.html">privatlivspolitikken</a>.</p>
</form>
</div></section>

<section class="smartpro"><div class="wrap two">
<div>
<h2>Bag StyrPro står SmartPro</h2>
<p>SmartPro er et integratorfirma, der har arbejdet med bygningsautomation på fuld tid siden 2002. Vi programmerer og idriftsætter KNX og DALI i boliger, erhverv, offentlige bygninger og industri, både nybyg og renovering. Vi underviser også i KNX og DALI som certificeret KNX Tutor.</p>
<p>StyrPro er værktøjet, vi selv har manglet. Når appen er god nok til vores egne opgaver, er den klar til jeres.</p>
<a class="btn primary" href="https://smartpro.dk">Besøg smartpro.dk</a>
</div>
<div>
<div class="facts">
<div><b>1996</b>første KNX-anlæg</div>
<div><b>2002</b>fuld tid med automation</div>
<div><b>KNX Tutor</b>kurser og certificering</div>
</div>
<p style="color:var(--muted)">Har du et projekt, der skal programmeres, idriftsættes eller fejlfindes, så skriv eller ring til SmartPro.</p>
</div>
</div></section>
'''

VEJ = '''
<div class="page-head"><div class="wrap"><h1>Vejledning</h1><p>Kom i gang med StyrPro. Vejledningen bliver udbygget, efterhånden som appen bliver færdig.</p></div></div>
<section><div class="wrap prose">
<p class="note">StyrPro er under udvikling. Det, der står her, beskriver første testversion og kan ændre sig undervejs.</p>
<h2>1. Før du starter</h2>
<ul>
<li>iPhone eller iPad med iOS/iPadOS 17 eller nyere.</li>
<li>En KNX IP-router eller et IP-interface på samme netværk som telefonen, eller adgang via VPN (se afsnit 7).</li>
<li>Projektet eksporteret fra ETS6 eller ETS5 som .knxproj.</li>
<li>Er projektet beskyttet med adgangskode i ETS, spørger StyrPro efter den ved import. Adgangskoden gemmes i nøgleringen på telefonen, så projektet kan åbnes igen næste gang.</li>
</ul>
<h2>2. Importér ETS-projektet</h2>
<ol>
<li>Læg .knxproj-filen i Filer på telefonen, fx via iCloud Drive, OneDrive eller AirDrop.</li>
<li>Åbn StyrPro og tryk <strong>Importér ETS-projekt (.knxproj)</strong> på Oversigt.</li>
<li>Vælg filen. Gruppeadresser, navne, rum, enheder og gruppeobjekter bliver hentet ind.</li>
</ol>
<p>Har gruppeadressen ingen datapunkttype i ETS, bruger StyrPro typen fra de koblede gruppeobjekter. Under Enheder kan du se, om hver enhed er downloadet fuldt fra ETS.</p>
<p>Det sidste projekt åbnes automatisk, næste gang du starter appen. Projektfilen bliver på telefonen og bliver ikke sendt nogen steder hen.</p>
<h2>3. Forbind til anlægget</h2>
<ol>
<li>Gå på det netværk, hvor IP-routeren sidder.</li>
<li>StyrPro søger selv efter IP-routere og IP-interfaces og viser, hvor mange tunneler der er ledige. Tryk på den rigtige, eller skriv IP-adressen ind.</li>
<li>Første gang spørger iOS, om StyrPro må bruge det lokale netværk. Svar Tillad, ellers kan appen ikke finde routeren.</li>
</ol>
<p>Under forbindelsen kan du vælge TCP i stedet for UDP, hvis IP-routeren kan KNXnet/IP v2. TCP er mere stabilt gennem VPN. Du kan også bede om en bestemt tunneladresse, fx 1.1.252. Lader du feltet stå tomt, vælger routeren.</p>
<p>Hvert ETS-projekt husker sin egen IP-router. Når du åbner StyrPro, og den IP-router, du brugte sidst, svarer på nettet, forbinder appen selv. Ellers står der Klar til at forbinde og routerens adresse på den store knap. På iPad står forbindelsen til venstre og projektet til højre.</p>
<p>Ryger forbindelsen, fx når telefonen har været låst, forbinder StyrPro selv igen. Skærmen kan holdes tændt, mens du er forbundet. Begge dele kan slås fra under Indstillinger (tandhjulet på Oversigt).</p>
<h2>4. Test gruppeadresserne</h2>
<ul>
<li>Vælg en adresse under GA-test, og send en værdi eller læs den aktuelle status. Værdien vises med enhed ud fra datapunkttypen.</li>
<li>Efter en skrivning tjekker StyrPro statusadressen, hvis der er en. Statusadressen gættes ud fra navnet og gruppeobjekterne, og du kan selv vælge en anden.</li>
<li>Giv adressen en vurdering: <strong>Godkendt</strong>, <strong>Virker ikke</strong> eller <strong>Opfølgning</strong>, og skriv en note. Med <strong>Godkend og næste</strong> går du videre til næste adresse i listen.</li>
<li>Centrale funktioner som "Sluk alt" skal bekræftes, før StyrPro sender første gang.</li>
<li>Filtrér på status, rum eller hovedgruppe, så du kan arbejde etage for etage. Filtret Opfølgning giver dig listen over det, du skal tilbage til.</li>
<li><strong>Læs alle</strong> springer over adresser, hvor intet gruppeobjekt har L-flaget, så du ikke får falske fejl.</li>
<li>Resultaterne gemmes løbende på telefonen pr. projekt, så intet går tabt, hvis appen lukkes.</li>
</ul>
<h2>5. Busmonitor</h2>
<p>Busmonitoren viser telegrammerne live med navne fra projektet og værdien afkodet med enhed. De rå bytes står under. Kender StyrPro ikke datapunkttypen, vises et kvalificeret gæt.</p>
<p>Filtrér på telegramtype, retning eller gentagelser, eller søg på gruppeadresse og fysisk adresse. Telegrammerne kan eksporteres som CSV eller som ETS-XML, der kan åbnes i ETS' diagnose.</p>
<p>Busmonitoren er en gruppemonitor via tunnelen. Den viser det, IP-routeren sender videre, og ikke ACK/NAK på linjen.</p>
<h2>6. Enheder</h2>
<ul>
<li>Se enhederne fra projektet med downloadstatus fra ETS, og læs serienummer og firmware fra enheden.</li>
<li>Find enheder i programmeringstilstand, slå programmeringstilstand til og fra, genstart eller master reset. Når du slår programmeringstilstand fra, spørger StyrPro bussen bagefter, ligesom ETS gør, så du kan se, om den faktisk gik ud.</li>
<li>Linjescan viser, hvilke enheder der svarer, hvilke der er i projektet men ikke svarer, og hvilke der svarer uden at være i projektet. Linjescan starter på den linje, du er forbundet til.</li>
<li>RF-linjer genkendes fra ETS. Batteridrevne RF-enheder sover det meste af tiden og svarer normalt ikke på linjescan, og det får du besked om.</li>
<li>Programmér fysisk adresse på en enhed i programmeringstilstand.</li>
</ul>
<h2>7. Testprotokol</h2>
<p>Når testen er færdig, laver StyrPro en protokol som PDF med jeres logo, anlæg, kunde, sagsnummer, dato, hvem der har testet, og resultatet pr. adresse med noter. Alle adresser kommer med, også dem der ikke er testet, så det er tydeligt, hvad der mangler. Der er felt til underskrift fra både integrator og kunde. Resultaterne kan også hentes som CSV.</p>
<p>Firmanavn, adresse, CVR og logo indstilles én gang under Indstillinger (tandhjulet på Oversigt).</p>
<h2 id="fjernadgang">8. Fjernadgang via Gira S1</h2>
<p>Sidder der en Gira S1 i anlægget, kan du bruge StyrPro hjemmefra eller fra kontoret. S1 laver en VPN-forbindelse ind i kundens netværk, og så forbinder StyrPro til IP-routeren, præcis som hvis du stod i tavlerummet.</p>
<h3>Det skal du bruge</h3>
<ul>
<li>Gira S1 med firmware 6.1 eller nyere, oprettet i Gira Geräteportal (deviceportal.gira.com), og adgang til den.</li>
<li>Appen OpenVPN Connect fra App Store. Den er gratis.</li>
<li>IP-adressen på IP-routeren i kundens netværk, fx 192.168.1.50.</li>
</ul>
<h3>Sådan gør du</h3>
<ol>
<li>Log ind i Gira Geräteportal, vælg S1 og gå til Fernzugriff / Remote access, VPN.</li>
<li>Opret en ny VPN-adgang med typen <strong>Eget netværk</strong> (Eigenes Netzwerk erstellen / Create your own network). Den anden type, direkte deltagelse i S1-netværket, virker ikke i OpenVPN Connect på iPhone.</li>
<li>Hent profilen (.ovpn) og læg den på telefonen. Åbn den, vælg Del, OpenVPN, og tryk Add.</li>
<li>Slå VPN til i OpenVPN Connect. Vent til der står Connected.</li>
<li>Åbn StyrPro, skriv IP-routerens lokale IP-adresse, port 3671, og tryk Forbind.</li>
</ol>
<h3>Godt at vide</h3>
<ul>
<li>StyrPro bruger tunneling med NAT, så det virker gennem VPN uden ekstra opsætning. Kan IP-routeren KNXnet/IP v2, så vælg TCP, det tåler forsinkelsen bedre. Routing (multicast) og automatisk søgning efter IP-routere går ikke gennem VPN. Skriv IP-adressen ind.</li>
<li>Har dit eget net samme adresseområde som kundens, fx 192.168.1.x begge steder, kan telefonen ikke finde vej. Slå wi-fi fra og brug mobildata, eller ret adresseområdet ét af stederne.</li>
<li>Telegrammerne er lidt langsommere end på stedet, fordi trafikken går via Giras server. Busmonitoren kan derfor halte lidt efter på et travlt anlæg.</li>
<li>Husk at afbryde i StyrPro og slå VPN fra igen, når du er færdig. Ellers holder du en af IP-routerens tunneler optaget.</li>
<li>Vi arbejder på at bygge VPN-forbindelsen ind i StyrPro, så du kun skal vælge S1-profilen i appen.</li>
</ul>
<h2>Demohus</h2>
<p>Vil du prøve appen uden anlæg, så tryk Demo på forsiden. StyrPro starter en simuleret IP-router med enheder og et lille projekt, så alle funktioner kan prøves. Demohuset har også en kaffemaskine på bussen. Den er tom.</p>
<h2>Kendte begrænsninger i testversionen</h2>
<ul>
<li>KNX Secure (IP Secure og Data Secure) er ikke understøttet endnu.</li>
<li>Appen forbinder med tunneling, også til en IP-router. Ren routing (multicast) kommer senere.</li>
<li>Appen findes kun på dansk indtil videre.</li>
</ul>
</div></section>
'''

SUP = '''
<div class="page-head"><div class="wrap"><h1>Support</h1><p>Spørgsmål, fejl eller forslag til StyrPro.</p></div></div>
<section><div class="wrap prose">
<h2>Kontakt</h2>
<p>Skriv til <a href="mailto:support@styrpro.dk">support@styrpro.dk</a>. Vi svarer normalt inden for to hverdage.</p>
<p>Skriv gerne med i mailen:</p>
<ul>
<li>Telefon eller iPad og iOS-version.</li>
<li>Version af StyrPro (står under Indstillinger, tandhjulet på Oversigt).</li>
<li>Fabrikat og model på IP-routeren eller IP-interfacet.</li>
<li>Hvad du gjorde, og hvad der skete. Et skærmbillede hjælper tit.</li>
</ul>
<p>Det letteste er at bruge <strong>Rapportér fejl</strong> under Indstillinger i appen. Så kommer version, enhed, forbindelse og de sidste 200 telegrammer automatisk med. Er der ingen mailkonto i Apples Mail, åbner appen delearket i stedet, så du kan sende med fx Outlook eller Gmail. Du kan også kopiere rapporten og sætte den ind i en mail selv.</p>
<p>Send ikke ETS-projektfiler eller adgangskoder, medmindre vi beder om det.</p>
<h2>Ofte stillede spørgsmål</h2>
<details><summary>Appen kan ikke finde min IP-router</summary><p>Tjek at telefonen er på samme netværk som IP-routeren, og at StyrPro har adgang til lokalt netværk under Indstillinger, Anonymitet og sikkerhed, Lokalt netværk. Gæstenet og netværk med klientisolering blokerer ofte for søgningen. Prøv i så fald at skrive IP-adressen ind manuelt.</p></details>
<details><summary>Tunnelen er optaget</summary><p>IP-routere og IP-interfaces har et begrænset antal tunnelforbindelser. Luk ETS eller andre programmer, der bruger samme tunnel, eller skriv en ledig tunneladresse i forbindelsesindstillingerne. Søgningen viser, hvor mange tunneler der er ledige, hvis routeren oplyser det.</p></details>
<details><summary>Importen fejler</summary><p>Kontrollér at filen er en .knxproj eksporteret fra ETS5 eller ETS6, og at adgangskoden er den, projektet er beskyttet med i ETS. Både ETS6- og ETS5-beskyttelse virker. Virker det stadig ikke, så brug Rapportér fejl i appen eller skriv til os.</p></details>
<details><summary>Kan jeg bruge StyrPro via Gira S1</summary><p>Ja, via S1's VPN og appen OpenVPN Connect. Vælg VPN-typen Eget netværk i Gira Geräteportal. Se <a href="vejledning.html#fjernadgang">Fjernadgang via Gira S1</a> i vejledningen.</p></details>
<details><summary>Understøtter StyrPro KNX Secure</summary><p>Ikke endnu. IP Secure og Data Secure er det næste, vi arbejder på.</p></details>
<details><summary>Hvad koster appen</summary><p>Der kommer en gratis udgave med de grundlæggende funktioner og et Pro-abonnement med det hele. Prisen er ikke fastlagt endnu. Under testen er alt gratis.</p></details>
<h2>Udgiver</h2>
<p>SmartPro ApS<br>Herfølge<br>CVR 42953466<br><a href="https://smartpro.dk">smartpro.dk</a></p>
</div></section>
'''

PRIV = '''
<div class="page-head"><div class="wrap"><h1>Privatlivspolitik</h1><p>Gælder for appen StyrPro og hjemmesiden styrpro.dk. Senest opdateret december 2026.</p></div></div>
<section><div class="wrap prose">
<h2>Kort fortalt</h2>
<ul>
<li>StyrPro gemmer dine projekter og testresultater på din egen enhed.</li>
<li>Appen har ingen konto, ingen reklamer og ingen sporing.</li>
<li>Hjemmesiden bruger ikke cookies og ingen statistik- eller reklameværktøjer.</li>
<li>Vi får kun oplysninger om dig, hvis du selv skriver til os.</li>
</ul>
<h2>Dataansvarlig</h2>
<p>SmartPro ApS, Herfølge, CVR 42953466. Kontakt: <a href="mailto:support@styrpro.dk">support@styrpro.dk</a>.</p>
<h2>Appen</h2>
<h3>Data på din enhed</h3>
<p>ETS-projekter, gruppeadresser, testresultater og protokoller gemmes lokalt på din iPhone eller iPad. Har du slået iCloud-backup til, indgår de i din egen backup hos Apple. Vi har ikke adgang til dem.</p>
<h3>Netværk</h3>
<p>Appen forbinder til KNX IP-routere og IP-interfaces på dit lokale netværk. Den trafik går direkte mellem din enhed og anlægget og bliver ikke sendt til os.</p>
<h3>Protokoller og deling</h3>
<p>Når du sender en testprotokol fra appen, bruger den iOS' egen deling. Du bestemmer selv, hvem der modtager den.</p>
<h3>Køb</h3>
<p>Køb og abonnementer håndteres af Apple via App Store. Vi modtager ikke dine betalingsoplysninger.</p>
<h3>Nedbrud og test</h3>
<p>Er du tester via TestFlight, deler Apple dit navn, din mail og eventuelle nedbrudsrapporter og feedback med os, som beskrevet i Apples vilkår for TestFlight. Vi bruger det kun til at rette fejl og kontakte dig om testen. Har du slået deling af analysedata til i iOS, kan vi via App Store Connect se anonyme nedbrudsrapporter.</p>
<h2>Hjemmesiden</h2>
<p>styrpro.dk er en statisk side, der hostes af GitHub Pages. GitHub registrerer teknisk set besøgendes IP-adresse af hensyn til drift og sikkerhed. Se <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHubs privatlivserklæring</a>. Siden henter ingen skrifttyper eller scripts fra andre tjenester.</p>
<p>Formularen til testertilmelding sendes til en lille formularside hos vores webhotel Simply.com i Danmark (form.styrpro.dk), som videresender oplysningerne til os som en mail og sender dig en bekræftelse med linket til testversionen. Formularsiden gemmer ikke oplysningerne og sætter ingen cookies. Simply.com registrerer som andre webhoteller IP-adresser i serverlogs af hensyn til drift og sikkerhed.</p>
<h2>Når du skriver til os</h2>
<p>Skriver du til support eller melder dig som tester, gemmer vi mailen og de oplysninger, du selv giver. Grundlaget er vores legitime interesse i at besvare henvendelsen og gennemføre testen (databeskyttelsesforordningen art. 6, stk. 1, litra f). Vi sletter henvendelser, når de ikke længere er relevante, og senest tre år efter sidste kontakt.</p>
<h2>Dine rettigheder</h2>
<p>Du har ret til indsigt, berigtigelse, sletning, begrænsning og indsigelse. Skriv til <a href="mailto:support@styrpro.dk">support@styrpro.dk</a>. Du kan klage til <a href="https://www.datatilsynet.dk">Datatilsynet</a>.</p>
<h2>Ændringer</h2>
<p>Ændrer vi i politikken, opdaterer vi datoen øverst på siden.</p>
</div></section>
'''

E404 = '''
<div class="page-head"><div class="wrap"><h1>Gruppeadressen findes ikke</h1><p>Siden, du leder efter, er ikke i projektet. Måske er den slettet i ETS og aldrig downloadet.</p></div></div>
<section><div class="wrap prose">
<p style="font-family:var(--mono);color:var(--muted)">L_Data.con: NAK. Prøvet 3 gange.</p>
<p><a class="btn primary" href="/">Tilbage til forsiden</a></p>
</div></section>
'''

write('index.html','StyrPro · KNX-styring og idriftsættelse','StyrPro er en app til iPhone og iPad til idriftsættelse, test og fejlfinding af KNX-anlæg. Fra SmartPro.','',INDEX)
write('vejledning.html','Vejledning · StyrPro','Sådan kommer du i gang med StyrPro.','vej',VEJ)
write('support.html','Support · StyrPro','Support til StyrPro.','sup',SUP)
write('privatliv.html','Privatlivspolitik · StyrPro','Privatlivspolitik for StyrPro.','',PRIV)
write('404.html','Siden findes ikke · StyrPro','','',E404.replace('href="/"','href="/"'))
