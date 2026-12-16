# styrpro.dk

Statisk hjemmeside til StyrPro. Ingen byggetrin, ingen cookies, ingen eksterne skrifttyper.

- Sider: forside, vejledning, support, privatlivspolitik, 404.
- Header og footer ligger i `_kilde/build.py`. Ret der og kør `python3 _kilde/build.py .` fra denne mappe.
- Delingsbilledet til LinkedIn, Facebook mv. er `og.jpg` (1200×630). Meta-tags, canonical og schema.org laves af `build.py`.
- `robots.txt` og `sitemap.xml` ligger i roden. Kommer der en ny side, så tilføj den i `sitemap.xml` og i `PATHS` i `build.py`.
- Skal hostes fra et offentligt repo med GitHub Pages (GitHub Free kan ikke køre Pages fra et privat repo).
- Testertilmeldingen og idé-formularen poster til https://form.styrpro.dk/tilmeld.php (Simply webhotel, mappe /form). Kilden ligger i `_form/tilmeld.php`. Den sender en mail til test@styrpro.dk og redirecter tilbage med ?tilmelding=tak eller fejl.
