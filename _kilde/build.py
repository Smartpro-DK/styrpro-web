"""Bygger styrpro.dk: python3 _kilde/build.py (fra roden af repoet)."""
import pathlib
K = pathlib.Path(__file__).parent; UD = K.parent
V = '18'  # hæv ved ændring i side.css
SITE = 'https://styrpro.dk/'
SIDER = {  # fil: (titel, beskrivelse)
 'index.html': ('StyrPro · Test og aflevering af KNX-anlæg', 'StyrPro er en app til iPhone og iPad til test og aflevering af KNX-anlæg. Test gruppeadresserne, lav testprotokollen og funktionsafprøv belysningen, også uden KNX.'),
 'vejledning.html': ('Vejledning · StyrPro', 'Kom i gang med StyrPro: importér ETS-projektet, forbind til IP-routeren, test gruppeadresserne og lav testprotokollen. Også FA af belysning og fjernadgang via Gira S1.'),
 'support.html': ('Support · StyrPro', 'Hjælp til StyrPro: kontakt, fejlrapport og svar på de mest almindelige spørgsmål om IP-router, tunneler, import og KNX Secure.'),
 'privatliv.html': ('Privatlivspolitik · StyrPro', 'Privatlivspolitik for appen StyrPro og hjemmesiden styrpro.dk.'),
 '404.html': ('Siden findes ikke · StyrPro', '')}
LD = '<script type="application/ld+json">{"@context":"https://schema.org","@type":"SoftwareApplication","name":"StyrPro","applicationCategory":"UtilitiesApplication","operatingSystem":"iOS 17, iPadOS 17","inLanguage":"da","url":"https://styrpro.dk/","image":"https://styrpro.dk/og.jpg","description":"App til iPhone og iPad til test og aflevering af KNX-anlæg.","offers":{"@type":"Offer","price":"0","priceCurrency":"DKK"},"publisher":{"@type":"Organization","name":"SmartPro ApS","url":"https://smartpro.dk","vatID":"DK42953466"}}</script>\n'
MENU = [('./#test', 'Test'), ('./#fa', 'FA af belysning'), ('vejledning.html', 'Vejledning'), ('support.html', 'Support')]
bund = (K / 'bund.html').read_text('utf-8')
for f, (t, d) in SIDER.items():
    fs = f == 'index.html'; url = SITE + ('' if fs else f); rod = '/' if f == '404.html' else ''
    m = '<meta name="robots" content="noindex">' if f == '404.html' else f'''<meta name="description" content="{d}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="StyrPro"><meta property="og:locale" content="da_DK">
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}og.jpg?v={V}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Testprotokol fra StyrPro sammen med en telefon og en busklemme"><meta name="twitter:card" content="summary_large_image">'''
    nav = ''.join(f'<a href="{(a[2:] if fs and a.startswith("./") else rod + a.replace("./", "") if rod else a)}"{" aria-current=page" if a == f else ""}>{n}</a>' for a, n in MENU)
    if fs: krop = (K / 'forside.html').read_text('utf-8'); krop, js = krop.split('</main>'); krop += '</main>\n'
    else: h, b = (K / f).read_text('utf-8').split('<!--TEKST-->'); krop, js = f'<main><div class="ph">{h.strip()}</div>\n<div class="pro">{b}</div></main>\n', ''
    b = bund.replace('href="', 'href="/').replace('"/mailto', '"mailto') if rod else bund
    (UD / f).write_text(f'''<!DOCTYPE html>
<html lang="da"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title>
{m}
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="{rod}favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{rod}side.css?v={V}">
{LD if fs else ''}</head><body>
<header class="top"><b><a href="{rod or './'}">StyrPro</a></b><nav aria-label="Menu">{nav}</nav></header>
{krop}{b}{js.strip()}
</body></html>
''', 'utf-8')
print(len(SIDER), 'sider')
