# Bugetul lunii – din extrasul de cont

Pagina: https://claude.ai/artifact/8dUV9QoJpv6SwadAprqv2V

Încarci extrasul de cont (CSV) și vezi pe loc:
- **cât ai cheltuit în lună, pe categorii** (alimente, transport, utilități, abonamente…), cu procentul din total;
- **comparația cu luna trecută**, în titlu și pe fiecare categorie (dacă extrasul are mai multe luni);
- **plățile care se repetă lunar** (abonamente, facturi fixe) și cât fac pe lună;
- **veniturile, ce rămâne** și ce ai mutat în (sau adus din) alte conturi ale tale;
- **unde ai cheltuit cel mai mult** și lista tuturor tranzacțiilor.

Fișierul se citește **doar în browserul tău** și nu pleacă nicăieri; testul verifică asta. La deschidere, pagina încarcă doar fonturile (de la Google Fonts). Dacă extrasul are litere chirilice sau grecești, browserul poate cere de acolo și setul acela de litere, fără nimic din fișier.

## Cum o folosești

1. Descarcă din aplicația băncii istoricul tranzacțiilor ca **CSV** (vezi mai jos).
2. Deschide pagina și apasă **„Alege extrasul CSV”** (merge și din tastatură, cu Tab și Enter), sau trage fișierul peste pagină.
3. Alege luna din meniul de sus.
4. Dacă o tranzacție e în categoria greșită, schimb-o din meniul ei din listă. Toate plățile la același comerciant se mută odată, iar pagina ține minte corectura în acest browser. **„Uită corecturile”** le șterge.
5. Pentru Excel sau Google Sheets: deschide „Exportă luna cu categorii (CSV)” → **Copiază** → lipește.

Dacă pagina nu recunoaște coloanele fișierului, îți cere să alegi care e data, care e descrierea și care e suma.

## Cum scoți CSV-ul din bancă

Pașii diferă de la o bancă la alta și se schimbă des. Ce am putut verifica pe 5 decembrie 2026:

- **BCR, George (web):** după manualul George Web, din cont → **Extrase de cont** → **Generează** → alegi intervalul și formatul **CSV** (sau PDF). Un extras acoperă cel mult 90 de zile, până la 12 luni în urmă. Din **Istoric tranzacții** există și butonul **„Exportă”**, dar manualul nu spune în ce formate.
- **Revolut:** după pagina de ajutor Revolut: **Home** → sub sold, **Accounts** → alegi moneda → **More (…)** → **Statement** → perioada, **Excel** → **Generate**. Revolut nu dă CSV direct, ci Excel: salvează-l ca CSV (pasul de mai jos).
- **Banca Transilvania, ING și altele:** n-am găsit pași oficiali clari. În aplicație, caută la cont **„Extras”**, **„Export”** sau **„Descarcă”** și alege **CSV** sau **Excel**.
- **Dacă banca îți dă Excel (.xlsx):** deschide-l în Excel sau Google Sheets → Fișier → Salvează ca / Descarcă → **CSV**. Apoi încarcă CSV-ul.
- **Dacă banca îți dă doar PDF:** pagina nu-l citește încă. Etapa opțională 4 adaugă citirea PDF-ului pentru banca ta dacă trimiți un extras exemplu cu numele și sumele modificate.

Formatele încercate în teste (toate cu date fictive; niciunul nu e un extras real):
- Revolut: virgulă, sumă cu semn, dată cu oră, un rând în EUR lăsat deoparte, plus alimentări („Top-Up”), schimb valutar („Exchanged to EUR”) și economii („To RON Savings”), socotite ca transferuri;
- două extrase în stil BT:
  - descrieri cu virgule între ghilimele, prefixe „Plata la POS non-BT cu card VISA…” și un rând de total la final;
  - descrieri cu „;” înăuntru, ca în exemplele publice („…card VISA;EPOS 02/10/2026 … TID:… NETFLIX.COM … RRN:…;REF: …”), cu debitul cu minus;
- o bancă românească cu rânduri înainte de antet, debit și credit separate, sume „1.234,56” și codare Windows-1250;
- un antet cu „Suma debit” și „Suma credit”;
- o tranzacție pe mai multe rânduri (data în litere, apoi rânduri cu „Nr. card”, „Terminal: …” sau „Beneficiar: …”), cum descriu exportul ING alte programe publice. Nu e verificat pe un extras ING real. Rândurile de total sau de sold nu se lipesc de tranzacții;
- un fișier cu ghilimele;
- un fișier cu antet necunoscut;
- date scrise lună/zi/an (de exemplu dintr-un Google Sheets în engleză). Pagina le recunoaște când o zi trece de 12 și spune asta sub titlu.

## Categoriile

Se aleg după numele comerciantului, de exemplu: Kaufland, Lidl → Alimente; OMV, Bolt (curse), STB → Transport; Bolt Food (BOLT.EU/D) → Restaurante; Enel, Digi → Utilități; Netflix, Spotify → Abonamente; Glovo, Tazz → Restaurante și livrări. Ce nu e recunoscut ajunge la „Altele”, de unde îl muți tu o dată. Sumele pozitive sunt venituri.

**Transferurile** nu intră nici la cheltuieli, nici la venituri, ci apar separat: „Mutat în alte conturi” și „Adus din alte conturi”. Sunt socotite transferuri:
- contul sau depozitul de economii;
- transferul între conturile tale;
- schimbul valutar și alimentările Revolut („Top-Up by …”).

Un transfer către altă persoană (chiria, de exemplu) e cheltuială și ajunge la „Altele”. Dacă e de fapt către alt cont al tău, mută-l o dată la „Transferuri”. Pagina ține minte corectura după numele beneficiarului, așa că alte transferuri, către alte persoane, nu se mută odată cu el.

**Rambursările** (refund, retur, anulare, stornare) nu sunt venituri: scad din categoria comerciantului. Dobânda și cashback-ul sunt venituri. Comparația cu luna trecută folosește aceeași socoteală ca totalul lunii.

**Se repetă lunar** înseamnă:
- același comerciant în cel puțin două luni;
- cel mult două plăți pe lună;
- suma la ±3%;
- toate plățile în aceeași săptămână a lunii (30 și 2 se socotesc apropiate).

Transferurile și retragerile de numerar nu intră aici. Un abonament care s-a scumpit sau o plată cu sume diferite în fiecare lună (de exemplu iCloud împreună cu alte cumpărături Apple) poate scăpa.

**Ce lasă deoparte pagina, și spune asta sub titlu:**
- tranzacțiile în altă monedă decât lei;
- rândurile fără o dată sau o sumă citibilă (de exemplu rândurile de total);
- tranzacțiile anulate sau în așteptare, când extrasul are o coloană de stare (State, Stare, Status).

La alegerea manuală, pagina acceptă o singură coloană de sumă, cu minus la plăți. Dacă banca are coloane separate pentru debit și credit și pagina nu recunoaște antetul, redenumește în Excel coloanele în **Data**, **Descriere**, **Debit** și **Credit**, apoi salvează din nou ca CSV.

Comisioanele trecute separat (de exemplu coloana „Fee” la Revolut) nu se adună.

## Pentru dezvoltare

```
python3 gen_date_test.py     # extrasele fictive și totalurile așteptate (date_test/)
node test.cjs                # testele Playwright (adaugă --capturi pentru capturi de ecran)
```
Republicarea se face cu unealta Artifact, pe același fișier (`projects/buget-extras/index.html`), ca să rămână același link.

Fișiere: `index.html` (pagina), `gen_date_test.py`, `date_test/`, `test.cjs`.
