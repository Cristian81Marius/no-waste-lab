# Bugetul lunii – din extrasul de cont

Pagina: https://claude.ai/artifact/8dUV9QoJpv6SwadAprqv2V

Încarci extrasul de cont (CSV) și vezi pe loc:
- **cât ai cheltuit în lună, pe categorii** (alimente, transport, utilități, abonamente…), cu procentul din total;
- **comparația cu luna trecută**, în titlu și pe fiecare categorie (dacă extrasul are mai multe luni);
- **plățile care se repetă lunar** (abonamente, facturi fixe) și cât fac pe lună;
- **veniturile, ce rămâne** și ce ai mutat în alte conturi tale;
- **unde ai cheltuit cel mai mult** și lista tuturor tranzacțiilor.

Fișierul se citește **doar în browserul tău**: pagina nu trimite nimic nicăieri (testul verifică asta).

## Cum o folosești

1. Descarcă din aplicația băncii istoricul tranzacțiilor ca **CSV** (vezi mai jos).
2. Deschide pagina și apasă **„Alege extrasul CSV”**, sau trage fișierul peste pagină.
3. Alege luna din meniul de sus.
4. Dacă o tranzacție e în categoria greșită, schimb-o din meniul ei din listă. Toate plățile la același comerciant se mută odată, iar pagina ține minte corectura în acest browser. **„Uită corecturile”** le șterge.
5. Pentru Excel sau Google Sheets: deschide „Exportă luna cu categorii (CSV)” → **Copiază** → lipește.

Dacă pagina nu recunoaște coloanele fișierului, îți cere să alegi care e data, care e descrierea și care e suma.

## Cum scoți CSV-ul din bancă

Pașii diferă de la o bancă la alta și se schimbă des. Ce am putut verifica pe 5 decembrie 2026:

- **BCR – George (web):** manualul George Web spune că din contul tău → **Extrase de cont** → „Generează” poți alege **CSV** (sau PDF). Din **Istoric tranzacții** există și butonul **„Exportă”**, dar manualul nu spune în ce formate.
- **Banca Transilvania, Revolut, ING și altele:** n-am găsit pași oficiali clari pentru export CSV. În aplicație, caută **„Extras”**, **„Export”** sau **„Descarcă”** la cont și alege **CSV** sau **Excel**.
- **Dacă banca îți dă Excel (.xlsx):** deschide-l în Excel sau Google Sheets → Fișier → Salvează ca / Descarcă → **CSV**. Apoi încarcă CSV-ul.
- **Dacă banca îți dă doar PDF:** pagina nu-l citește încă. Etapa opțională 4 adaugă citirea PDF-ului pentru banca ta dacă trimiți un extras exemplu cu numele și sumele modificate.

Formatele încercate în teste (date fictive):
- Revolut (virgulă, sumă cu semn, dată cu oră);
- o bancă românească cu rânduri înainte de antet, debit și credit separate, sume „1.234,56” și codare Windows-1250;
- un fișier cu ghilimele;
- un fișier cu antet necunoscut.

## Categoriile

Se aleg după numele comerciantului, de exemplu: Kaufland, Lidl → Alimente; OMV, Bolt, STB → Transport; Enel, Digi → Utilități; Netflix, Spotify → Abonamente; Glovo, Tazz → Restaurante și livrări. Ce nu e recunoscut ajunge la „Altele”, de unde îl muți tu o dată. Sumele pozitive sunt venituri. „Transfer către…” și contul de economii sunt transferuri și nu intră la cheltuieli.

**Se repetă lunar** înseamnă:
- același comerciant în cel puțin două luni;
- cel mult două plăți pe lună;
- suma la ±3%;
- ziua lunii la ±6 zile.

## Pentru dezvoltare

```
python3 gen_date_test.py     # extrasele fictive și totalurile așteptate (date_test/)
node test.cjs                # testele Playwright (adaugă --capturi pentru capturi de ecran)
```
Republicarea se face cu unealta Artifact, pe același fișier (`projects/buget-extras/index.html`), ca să rămână același link.

Fișiere: `index.html` (pagina), `gen_date_test.py`, `date_test/`, `test.cjs`.
