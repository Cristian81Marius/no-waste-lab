# HANDOFF – buget din extras

Făcut: etapele 1, 2, 3 și 5 (în review); etapa 4 (PDF) e sărită până vine un extras exemplu.
- `index.html` e publicat ca artefact: https://claude.ai/artifact/8dUV9QoJpv6SwadAprqv2V (privat).
- Pagina se deschide cu un exemplu fictiv, marcat „Exemplu”. Pentru un CSV încărcat, recunoaște antetul (sau îți cere coloanele), apoi arată barele pe categorii, cifrele lunii, comercianții principali și lista de tranzacții.
- `python3 gen_date_test.py && node test.cjs --capturi` trece pe 4 formate fictive (Revolut, bancă RO cu debit/credit și Windows-1250, cu ghilimele, antet necunoscut) × 2 luni. Testul verifică și că nu există cereri în rețea și că la 375 px nu apare scroll orizontal.

- Etapa 2:
  - „Se repetă lunar”: același comerciant în cel puțin 2 luni, cel mult 2 plăți pe lună, sumă în ±3%, ziua lunii în ±6;
  - comparația pe categorii cu luna anterioară (`#totaluri[data-comparatie]`) și în titlu;
  - exemplul de la deschidere are octombrie și noiembrie;
  - testul verifică abonamentele plantate și lista de comercianți permiși (`permise_ca_repetate`).

- Etapa 3:
  - în listă, categoria e un meniu; corectura se aplică tuturor plăților la același comerciant și se ține minte în `localStorage` (`buget-reguli`, în try/catch);
  - „Uită corecturile” cere confirmare;
  - exportul e un text CSV cu buton „Copiază”;
  - testul verifică: corectura, memoria după reîncărcare, exportul și funcționarea fără stocare.

- Etapa 5: README (ce face, cum se folosește, cum scoți CSV-ul din bancă, regulile).

**Stare la 5.12, ~05:40 (rularea de sâmbătă 04:10): toate etapele obligatorii sunt `done`.**
- Etapa 5 a trecut review-ul în runda 4, etapele 1 și 2 în runda 6, iar etapa 3 în runda 7.
- Runda 8 a verificat schimbările de după runda 7.
- Ideea e `in_review` și așteaptă ca utilizatorul să încerce pagina pe extrasul lui. Artefactul e la versiunea 11.
- Următorul pas e doar la cerere: feedback-ul utilizatorului sau etapa 4 (PDF), dacă trimite un extras exemplu.

Runda 7–8, ce s-a mai schimbat:
- Bolt:
  - „BOLT.EU/O/…” (curse) și „BOLT.EU/D/…” (mâncare) dau numele „BOLT.EU/O” și „BOLT.EU/D”, iar D merge la Restaurante;
  - `marca` = litere (cu un punct sau cel puțin 4 litere, nu REF, RRN, AUT, TID, OP, NR sau FT) urmate de „/” sau „*”: nu e cod.
- Tipul operației (primul câmp până la „;”) se sare doar dacă mai are cel mult un cuvânt negeneric.
- Cuvintele de produs ale cardului sunt generice.
- Chei noi: „food bolt eu”, „transfer intern”, „alimentare cont”.

Runda 6, ce s-a schimbat:
- `comerciant()`:
  - primul câmp (până la „;”) e tipul operației dacă începe cu un cuvânt generic și după el vine un nume („Plata instant;POPESCU ION;…” → „POPESCU ION”, „Transfer BT Pay;…”);
  - cuvintele din X sau * („XXXX”, „XXXXXXXXXXXX1234”) sunt coduri.
- Coloana Type / Tip: `CARD_REFUND` (sau refund, retur, storno) e rambursare, chiar dacă descrierea e doar numele comerciantului. Câmpul `ramb` stă pe tranzacție și se dă mai departe la `categorie()`.
- Focusul:
  - conturul e cobalt pe fundal alb;
  - după „Uită corecturile” trece pe mesajul de stare.

Runda 5, ce s-a schimbat:
- `comerciant()`:
  - după „Beneficiar:”, „Ordonator:” sau „Terminal:” ia textul de după etichetă, până la eticheta următoare („In contul:”, „Banca:”, „Detalii:”, „Data:”…);
  - câmpurile despărțite de „;” sau „|” care au doar cuvinte generice și coduri se sar, iar numele vine din primul câmp rămas („P2P BTPay;POPESCU ANA” → „POPESCU ANA”);
  - e cod și un cuvânt care începe cu o cifră („4111XXXXXXXX1234”) sau are cel puțin 5 cifre („OP12345”, „FT26300ABC”, IBAN);
  - generice noi: intra, p2p, btpay, direct, anulare, refund, from, retur, rambursare, stornare.
- `categorie()`:
  - o sumă pozitivă cu refund / retur / anulare / stornare merge pe regulile comerciantului (rambursarea scade din categorie);
  - dobânda și cashback-ul sunt venituri;
  - transferurile au „economii” (prinde și „contul de economii”) și depozitele;
  - „top up by” în loc de „top up”, ca să nu prindă reîncărcările de telefon.
- Rândurile de continuare se lipesc doar dacă fișierul are cel puțin 2 și cel puțin un sfert din numărul tranzacțiilor, și niciodată rândurile Total, Sold sau Rulaj.
- Interfața:
  - focusul rămâne pe meniul de categorie după o corectură și trece pe titlu după „Folosește aceste coloane”;
  - pe telefon se vede și comparația pe categorii.
Etapa 4 (PDF, cu pdf.js) se face doar dacă utilizatorul trimite un extras exemplu anonimizat.

Runda 4, ce s-a schimbat:
- `comerciant()`:
  - „;” și „|” devin spații;
  - în prefix se sar doar cuvintele fără litere, etichetele lipite de cod (`TID:…`, `REF:…`, `RRN:…`) și IBAN-urile;
  - un cuvânt LITERE+CIFRE („OMV4021”) dă literele lui;
  - numele se oprește la o etichetă („Data:”);
  - cuvinte generice noi: debit, cardul, op, inter, canal, electronic, terminal, retragere, numerar, ordonator, beneficiar.
- Transferuri:
  - „transfer catre” nu mai e transfer, pentru că chiria sau banii trimiși cuiva sunt cheltuieli;
  - au intrat: alimentările, schimbul valutar și economiile Revolut, plus „conturi proprii”;
  - se verifică înaintea regulii „sumă pozitivă = venit”;
  - în cifre apar „Mutat în” și „Adus din alte conturi”.
- `detecteaza()`: „Suma debit” / „Suma credit” merg pe ramura debit/credit.
- Comparația cu luna trecută folosește totalul net, ca titlul (`peCategorii` + `cheltuieli`).
- Rândurile de continuare (doar descrierea, ca la ING) se lipesc de tranzacția de deasupra.
- Datele lună/zi/an sunt ghicite pe toată coloana (`ordineUS`) și spuse sub titlu.
- Interfața:
  - câmpul de fișier se poate folosi de la tastatură și se golește după citire;
  - cu panoul de coloane deschis, cifrele vechi se estompează.
- Teste:
  - formate noi: `bt_epos.csv`, `suma_debit.csv`, `multi_rand.csv`, plus Revolut cu transferuri;
  - cazurile din runda 4: coliziunea PIPERA, rambursarea, datele US.

Context:
- Republicarea: același `file_path` (`projects/buget-extras/index.html`) cu unealta Artifact păstrează URL-ul.
- Totalurile pentru teste sunt în `#totaluri[data-json]`; luna curentă în `#rezultat[data-luna]`.

Capcane:
- Sumele românești „1.234,56”; separatorul se detectează după frecvență în primele 20 de rânduri.
- Ordinea regulilor contează: „TAZZ BY EMAG” trebuie să fie la restaurante, iar „STB ABONAMENT” la transport. De aceea nu folosim cuvântul-cheie „abonament”.
- `zi()` e folosită și ca `.map(zi)`: al doilea argument e indexul, de aceea `us === true`.
- Exporturile de bancă reale n-au fost văzute; formatele BT cu „;” și ING pe mai multe rânduri sunt după descrieri publice.
- Fișierele Windows-1250 se citesc cu TextDecoder, după ce încercarea UTF-8 (fatal) eșuează.
