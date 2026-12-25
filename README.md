# styrpro.dk

Statisk hjemmeside til StyrPro. Ingen byggetrin, ingen cookies, ingen eksterne skrifttyper.

- Sider: forside, vejledning, support, privatlivspolitik, 404.
- Kilden ligger i `_kilde/`: forside.html, vejledning.html, support.html, privatliv.html og bund.html. Ret der, og kør `python3 _kilde/build.py`. Udseendet ligger i `side.css`.
- Billederne er lavet i 3D (Blender). Skærmene er tegnet efter appen. Ret kun tekst om funktioner, når testerne har dem i den udgivne version.
- Delingsbilledet til LinkedIn, Facebook mv. er `og.jpg` (1200×630). Meta-tags, canonical og schema.org laves af `build.py`.
- `robots.txt` og `sitemap.xml` ligger i roden. Kommer der en ny side, så tilføj den i `sitemap.xml` og i `SIDER` i `build.py`.
- Skal hostes fra et offentligt repo med GitHub Pages (GitHub Free kan ikke køre Pages fra et privat repo).
- Testertilmeldingen poster til https://form.styrpro.dk/tilmeld.php (Simply webhotel, mappe /form). Kilden ligger i `_form/tilmeld.php`. Den sender en mail til test@styrpro.dk og redirecter tilbage med ?tilmelding=tak eller fejl. Grænser mod misbrug (pr. IP-adresse og pr. døgn) står øverst i filen, og tællingen ligger i `styrpro-graense.json` uden for webmappen på Simply.
- `tilmeld.php` lægges automatisk op på Simply af `.github/workflows/simply-form.yml`, når filen ændres på main. Det kræver secrets `SIMPLY_FTP_SERVER`, `SIMPLY_FTP_USER` og `SIMPLY_FTP_PASSWORD` (og evt. variablen `SIMPLY_FTP_PATH`, standard `/form/`). Kan også køres manuelt under Actions.
