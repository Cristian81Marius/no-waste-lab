# Plan – buget din extras

## [x] Etapa 1 – Pagina care citește CSV-ul și arată totalurile pe categorii
**Livrabil:** `index.html` publicat ca artefact. Încarci un CSV, pagina recunoaște coloanele (sau le alegi tu) și arată totalurile lunii pe categorii, plus lista tranzacțiilor.
**Criterii de acceptare:**
- `node test.cjs` (Playwright) trece (*modificat la execuție: `.cjs` în loc de `.mjs`, ca `require("playwright")` să meargă din orice director*): pentru fiecare CSV fictiv din `date_test/`, totalurile pe categorii de pe pagină sunt egale cu cele din `date_test/asteptat.json`;
- un CSV cu antet necunoscut se poate folosi după ce alegi coloanele;
- pagina nu face nicio cerere în rețea după ce s-a încărcat (testul ascultă cererile);
- arată bine la 375 px lățime (captură de ecran).

## [x] Etapa 2 – Abonamentele și comparația cu luna trecută
**Livrabil:** secțiunea „Se repetă lunar” (comerciant, sumă, ultima dată) și comparația pe categorii cu luna anterioară, când CSV-ul are mai multe luni.
**Criterii de acceptare:**
- pe datele de test, toate abonamentele plantate sunt găsite și niciuna dintre cumpărăturile obișnuite nu e marcată abonament;
- diferențele față de luna trecută sunt calculate corect (test).

## [x] Etapa 3 – Categorii corectabile și export
**Livrabil:** muți o tranzacție în altă categorie, iar pagina ține minte regula pentru acel comerciant (în browser). Exportul CSV are categoriile puse.
*Modificat la execuție:* descărcările nu merg într-un artefact, așa că exportul e un text CSV pe care îl copiezi cu un buton.
**Criterii de acceptare:**
- după reîncărcarea paginii, regula se aplică din nou (test);
- pagina merge și fără stocare în browser (de exemplu, în modul privat), doar fără memorie.

## [ ] Etapa 4 (opțională) – Extrase PDF — *sărită deocamdată: lipsește extrasul exemplu*
**Livrabil:** citirea extrasului PDF de la banca ta, în browser (pdf.js).
**Criterii de acceptare:** extrasul exemplu dat de tine dă aceleași totaluri ca varianta lui CSV. Se sare dacă nu există exemplu.

## [x] Etapa 5 – Predarea
**Livrabil:** `README.md`: cum descarci CSV-ul din aplicația băncii (BT, BCR, ING, Revolut) și cum folosești pagina; linkul paginii în pagina proiectului.
**Criterii de acceptare:** toate testele trec, iar pașii pentru bănci sunt verificați pe paginile de ajutor ale băncilor.
*Modificat la execuție:* doar BCR George are pași oficiali clari (Extrase de cont → CSV). Pentru celelalte bănci, README-ul spune deschis că pașii nu sunt verificați și dă calea sigură: Excel → Salvează ca CSV.
