import os, sys
OUT = sys.argv[1]
V = '7'  # hæv ved ændring i style.css/script.js, så browsere henter den nye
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
<p class="lead">StyrPro er lavet til os, der idriftsætter, fejlfinder og afleverer KNX-anlæg. Importér ETS-projektet, test gruppeadresserne på stedet, hold øje med bussen og send kunden en testprotokol som PDF, når du går.</p>
<a class="btn primary" href="#tester">Bliv tester</a><a class="btn ghost" href="#funktioner">Se hvad den kan</a>
</div>
<div class="monitor" aria-label="Eksempel på busmonitor">
<div class="bar"><span class="dot"></span>Busmonitor · Demo · 1.1.250<span class="right">Ingen rigtig bus. Bare os.</span></div>
<div class="rows" id="rows" aria-hidden="true"></div>
<div class="controls">
<span>Prøv selv:</span>
<label><button class="switch" id="sw" type="button" aria-pressed="false" aria-label="Lys til/fra"></button> 1/1/9</label>
<label>Dæmp <input type="range" id="dim" min="0" max="100" value="70" aria-label="Dæmpning"></label>
<div class="lamp" id="lamp" aria-hidden="true"></div>
</div>
</div>
</div></section>

<section id="funktioner"><div class="wrap">
<h2>Det, du har brug for på pladsen</h2>
<p class="sub">Første version dækker det, vi selv står og mangler, når anlægget skal sættes i drift. Resten kommer, når det første virker ordentligt.</p>
<div class="grid">
<div class="card"><span class="ico">.knxproj</span><h3>ETS-import</h3><p>Hent gruppeadresser og funktioner fra dit ETS-projekt, så du arbejder med de rigtige navne og datapunkttyper.</p></div>
<div class="card"><span class="ico">1/1/1</span><h3>Test af gruppeadresser</h3><p>Læs og skriv over KNX IP. Marker hver adresse som OK eller fejl, mens du går rundt i huset.</p></div>
<div class="card"><span class="ico">L_Data.ind</span><h3>Busmonitor</h3><p>Se telegrammerne live med navne fra projektet. Filtrér på adresse eller afsender, når der er travlt på bussen.</p></div>
<div class="card"><span class="ico">PDF</span><h3>Testprotokol</h3><p>Testresultaterne bliver til en protokol som PDF med dato, anlæg og resultat pr. adresse. Klar til aflevering.</p></div>
</div>
<div class="grid" style="margin-top:18px">
<div class="card later"><span class="ico">Senere</span><h3>KNX Secure</h3><p>Understøttelse af Secure-tunneling kommer i en senere version.</p></div>
<div class="card later"><span class="ico">Senere</span><h3>Slutbrugerdel</h3><p>Integratoren sender en profil til kunden, som så kan betjene rummene fra telefonen.</p></div>
<div class="card later"><span class="ico">Senere</span><h3>Flere sprog</h3><p>Dansk først. Engelsk derefter, og svensk og norsk når der er brug for det.</p></div>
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
<p><label>ETS-version<br><select name="ets" style="width:100%;padding:10px;border:1px solid #ccc;border-radius:8px;font:inherit"><option>ETS6</option><option>ETS5</option><option>Begge</option></select></label></p>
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
<li>iPhone eller iPad med en nyere iOS/iPadOS.</li>
<li>En KNX IP-router eller et IP-interface på samme netværk som telefonen.</li>
<li>Eksport af projektet fra ETS6 eller ETS5 som .knxproj.</li>
<li>Er projektet beskyttet med adgangskode i ETS, skal du bruge den ved import.</li>
</ul>
<h2>2. Importér ETS-projektet</h2>
<ol>
<li>Læg .knxproj-filen i Filer på telefonen, fx via iCloud Drive, OneDrive eller AirDrop.</li>
<li>Åbn StyrPro og vælg Nyt anlæg, Importér fra ETS.</li>
<li>Vælg filen. Gruppeadresser, navne og datapunkttyper bliver hentet ind.</li>
</ol>
<p>Projektfilen bliver på telefonen. Den bliver ikke sendt nogen steder hen.</p>
<h2>3. Forbind til anlægget</h2>
<ol>
<li>Gå på det netværk, hvor IP-routeren sidder.</li>
<li>StyrPro søger efter IP-routere og IP-interfaces. Vælg den rigtige, eller skriv IP-adressen ind.</li>
<li>Første gang spørger iOS, om StyrPro må bruge det lokale netværk. Svar ja, ellers kan appen ikke finde routeren.</li>
</ol>
<h2>4. Test gruppeadresserne</h2>
<ul>
<li>Vælg en adresse og send en værdi, eller læs den aktuelle status.</li>
<li>Marker adressen som OK eller fejl, og skriv en kort note ved fejl.</li>
<li>Du kan filtrere på hovedgruppe, rum eller status, så du kan arbejde etage for etage.</li>
</ul>
<h2>5. Busmonitor</h2>
<p>Busmonitoren viser telegrammerne live med navne fra projektet. Filtrér på gruppeadresse eller fysisk adresse, når du leder efter en bestemt afsender.</p>
<h2>6. Testprotokol</h2>
<p>Når testen er færdig, laver StyrPro en protokol som PDF med anlæg, dato, hvem der har testet, og resultatet pr. adresse. Den kan sendes direkte fra appen.</p>
<h2 id="fjernadgang">7. Fjernadgang via Gira S1</h2>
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
<li>StyrPro bruger tunneling med NAT, så det virker gennem VPN uden ekstra opsætning. Routing (multicast) og automatisk søgning efter IP-routere går ikke gennem VPN. Skriv IP-adressen ind.</li>
<li>Har dit eget net samme adresseområde som kundens, fx 192.168.1.x begge steder, kan telefonen ikke finde vej. Slå wi-fi fra og brug mobildata, eller ret adresseområdet ét af stederne.</li>
<li>Telegrammerne er lidt langsommere end på stedet, fordi trafikken går via Giras server. Busmonitoren kan derfor halte lidt efter på et travlt anlæg.</li>
<li>Husk at afbryde i StyrPro og slå VPN fra igen, når du er færdig. Ellers holder du en af IP-routerens tunneler optaget.</li>
<li>Vi arbejder på at bygge VPN-forbindelsen ind i StyrPro, så du kun skal vælge S1-profilen i appen.</li>
</ul>
<h2>Kendte begrænsninger i første version</h2>
<ul>
<li>KNX Secure er ikke understøttet endnu.</li>
<li>Appen forbinder med tunneling, også til en IP-router. Ren routing (multicast) kommer senere.</li>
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
<li>Version af StyrPro (står under Indstillinger i appen).</li>
<li>Fabrikat og model på IP-routeren eller IP-interfacet.</li>
<li>Hvad du gjorde, og hvad der skete. Et skærmbillede hjælper tit.</li>
</ul>
<p>Send ikke ETS-projektfiler eller adgangskoder, medmindre vi beder om det.</p>
<h2>Ofte stillede spørgsmål</h2>
<details><summary>Appen kan ikke finde min IP-router</summary><p>Tjek at telefonen er på samme netværk som IP-routeren, og at StyrPro har adgang til lokalt netværk under Indstillinger, Anonymitet og sikkerhed, Lokalt netværk. Gæstenet og netværk med klientisolering blokerer ofte for søgningen. Prøv i så fald at skrive IP-adressen ind manuelt.</p></details>
<details><summary>Tunnelen er optaget</summary><p>IP-routere og IP-interfaces har et begrænset antal tunnelforbindelser. Luk ETS eller andre programmer, der bruger samme tunnel, eller vælg en anden tunnel i routeren.</p></details>
<details><summary>Importen fejler</summary><p>Kontrollér at filen er en .knxproj eksporteret fra ETS5 eller ETS6, og at adgangskoden er rigtig, hvis projektet er beskyttet. Virker det stadig ikke, så skriv til os.</p></details>
<details><summary>Kan jeg bruge StyrPro via Gira S1</summary><p>Ja, via S1's VPN og appen OpenVPN Connect. Vælg VPN-typen Eget netværk i Gira Geräteportal. Se <a href="vejledning.html#fjernadgang">Fjernadgang via Gira S1</a> i vejledningen.</p></details>
<details><summary>Understøtter StyrPro KNX Secure</summary><p>Ikke i første version. Det er planlagt til en senere version.</p></details>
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
