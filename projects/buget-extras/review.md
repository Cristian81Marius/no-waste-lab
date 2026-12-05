# Review – buget din extras

## 5 decembrie 2026, runda 1 (revizor separat)

Criteriile din plan erau îndeplinite la etapele 1, 2, 3 și 5. Revizorul a găsit probleme pe care testele nu le prindeau:
- **Etapa 1.**
  - Separatorul era ales greșit când descrierile aveau virgule între ghilimele, și atunci cifrele ieșeau false.
  - Rândurile cu o dată nerecunoscută dispăreau fără niciun mesaj.
  - Lunile invalide erau acceptate.
  - Antetul nu era găsit când avea rânduri de titlu deasupra.
  - Cuvintele-cheie scurte se potriveau greșit („atm” în „atmosfera”, „dona” în „donatie”).
- **Etapa 2:** ok. Sugestii: zilele să fie socotite peste capătul lunii, iar retragerile de numerar să nu intre la plățile repetate.
- **Etapa 3.** Numele comerciantului (cheia corecturii) se oprea la prefixele băncii („Plata la POS non-BT cu card VISA 4111 …”). Așa, o corectură muta și alți comercianți.
- **Etapa 5.**
  - Pașii Revolut sunt oficiali, nu „negăsiți”.
  - README-ul spunea că pagina nu trimite nimic, dar la deschidere încarcă fonturile.
  - Fereastra „±6 zile” era descrisă greșit.

Reparat de constructor:
- separatorul se numără în afara ghilimelelor;
- data, descrierea și suma trebuie să fie coloane diferite;
- datele se validează și se citesc și cu an din 2 cifre, în formatul aaaa/ll/zz și cu luna în litere;
- sume cu minus la final sau între paranteze, iar „-1.234” e citit ca mii;
- rândurile sărite și tranzacțiile în altă monedă sunt spuse sub titlu;
- antetul e primul rând cu cele mai multe coloane;
- la alegerea manuală, pagina ghicește singură coloanele;
- cheile de cel mult 5 litere se caută doar ca un cuvânt întreg; am adăugat „farmacie” și „asoc proprietari”;
- numele comerciantului se ia fără prefixele băncii și fără cuvintele cu cifre;
- la plățile repetate, zilele se socotesc peste capătul lunii și nu mai intră numerarul;
- exportul pune `'` în fața formulelor;
- un fișier care nu e CSV primește un mesaj clar;
- eticheta din listă nu se mai rupe pe telefon, iar banda de sus are contrast mai bun în tema întunecată;
- format nou în teste (stil BT, cu prefixe POS, virgule în ghilimele, rând de total) și cazurile-limită de mai sus;
- README corectat: pașii Revolut (din pagina oficială), limitele BCR, fonturile, ce lasă deoparte pagina.

## 5 decembrie 2026, runda 2

Verdict: etapele 2, 3 și 5 **ok**; etapa 1 **probleme**, trei mici:
- datele ISO cu „T” nu mai erau citite (regresie);
- panoul de coloane dispărea fără mesaj când nu ieșea nicio tranzacție;
- la antet necunoscut, suma ghicită era coloana de sold.

Reparat:
- datele cu „T”;
- „Folosește aceste coloane” verifică rezultatul nou;
- ghicirea sumei sare coloanele sold/balance/saldo și preferă coloana cu valori negative.

Mărunțișuri rezolvate:
- cheile scurte se potrivesc și cu cifre lipite („OMV4021”);
- numele comerciantului se oprește la primul cuvânt cu cifre, deci filialele OMV dau același comerciant, iar „BOLT.EU/O/…” dă „BOLT.EU”;
- separatorul e cel cu care rândurile au același număr de coloane;
- tranzacțiile anulate sau în așteptare (coloana State) se lasă deoparte și se spune;
- „31.02” și orele („10:05:26”) nu mai trec drept date.

Toate au teste.

## 5 decembrie 2026, runda 3

Verdict: etapele 1, 2 și 5 **ok**; etapa 3 **probleme**. Un cod după prefixul băncii (TID:…, IBAN, nr. factură, REF:…) dădea același nume la comercianți diferiți, așa că o corectură îi muta pe toți.

Reparat: prefixul sare și cuvintele cu cifre, la cuvintele generice s-au adăugat „transfer”, „către”, „ordin”, „nr”, „factură”, „ref” și „iban”, iar prefixul de litere („BOLT.EU”) se folosește doar când nu rămâne niciun cuvânt. Starea tranzacției se compară fără diacritice („În așteptare”). README: tranzacțiile anulate și sfatul pentru debit/credit la antet necunoscut. Toate cazurile au teste.

## 5 decembrie 2026, runda 4 (revizor separat, rularea de sâmbătă 04:10)

Testele existente trec (`python3 gen_date_test.py && node test.cjs --capturi`), iar reparațiile din rundele 1–3 funcționează. Revizorul a încercat formate realiste noi.

Verdict:
- **Etapa 5: ok** → `done`. De corectat mărunt în README: sfatul pentru antet necunoscut („redenumește coloanele în Data, Descriere, Debit, Credit”) și lista formatelor testate.
- **Etapa 1: probleme.**
  - Antetul „Suma debit” / „Suma credit”: „suma” se potrivea cu „Suma debit”, deci cheltuielile ieșeau venituri, iar salariul era sărit.
  - Revolut realist: „Top-Up by *1234” intra la Venituri, iar „Exchanged to EUR” și „To RON Savings” la cheltuieli.
- **Etapa 2: probleme.**
  - Pe descrierile BT cu „;” („…card VISA;EPOS 02/10/2026 … NETFLIX.COM …”), toți comercianții deveneau „VISA;EPOS”, iar „Se repetă lunar” rămânea goală.
  - Comparația cu luna trecută aduna doar sumele negative, iar totalul lunii era net (cu rambursări).
- **Etapa 3: probleme.**
  - Regresie din runda 3: „OMV4021 PIPERA”, „LIDL0087 PIPERA” și „XYZ0012 PIPERA” dădeau toate „PIPERA”, deci o corectură îi muta pe toți.
  - Același „;” din BT: o corectură muta toate plățile POS.

## 5 decembrie 2026, runda 5 (revizor nou, aceeași rulare)

Testele trec, iar reparațiile din runda 4 merg. Revizorul a încercat 10 extrase fictive noi și ~90 de descrieri realiste, în versiunea veche și în cea nouă.

Verdict: etapele 1, 2 și 3 au **probleme**.
- **Etapa 1:**
  - regresie: „Transfer către contul de economii” ieșea cheltuială (cheia era doar „cont economii”);
  - regresie: „Vodafone Top Up” ieșea transfer (cheia „top up” era prea largă);
  - problemă veche: rambursările („Anulare tranzactie POS … EMAG”, „Refund from eMAG”, „Retur DEDEMAN”) intrau la Venituri, deși README-ul spunea că scad din categorie;
  - un rând doar cu text („Total retrageri…”) se lipea tăcut de tranzacția de deasupra.
- **Etapa 3** (o corectură muta alți comercianți):
  - un card mascat cu litere („4111XXXXXXXX1234”), „OP12345” și „FT26300ABC” deveneau numele comerciantului;
  - „P2P BTPay;POPESCU ANA” dădea „P”;
  - pe ING, numele se oprea la „Beneficiar:” („Home'Bank”, „direct” pentru toți);
  - „Plata OP intra - canal electronic” dădea „intra - canal electronic” pentru toți.
- **Etapa 2:** logica e bună, dar coliziunile de nume strică „Se repetă lunar” pe date realiste.
- **Sugestii:**
  - focusul se pierde după o corectură și după „Folosește aceste coloane”;
  - pe telefon nu se vede comparația pe categorii;
  - „Dobândă cont economii” ar trebui să fie venit, iar „Constituire depozit” transfer.

## 5 decembrie 2026, runda 6 (revizor nou, aceeași rulare)

Testele trec, iar toate reparațiile din runda 5 funcționează. Revizorul a mai încercat extrase noi în stil BT (Mastercard, Maestro, chirie OP, depozit, dobândă, anulare POS) și BCR (diacritice, retur, economii): cifrele sunt corecte. Pagina merge fără stocare, nu face cereri în rețea după încărcare, se poate folosi de la tastatură și arată bine la 375 px.

Verdict:
- **Etapa 1: ok** → `done`.
- **Etapa 2: ok** → `done`. Lista „Se repetă lunar” depinde de numele comerciantului de la etapa 3.
- **Etapa 3: probleme.** Regresie: pasul cu câmpuri despărțite de „;” se oprea la primul câmp dacă tipul operației avea un cuvânt necunoscut. „Plata instant;POPESCU ION;…” și „Plata instant;IONESCU MARIA;…” dădeau amândouă „instant”, iar „Transfer BT Pay;…” dădea „Pay”, așa că o corectură muta și alți beneficiari.
- **Sugestii:**
  - Revolut `CARD_REFUND` cu descrierea doar numele comerciantului e socotit venit;
  - cardurile mascate cu „XXXX” separat de cifre;
  - contrastul conturului de focus pe fundal alb;
  - focusul după „Uită corecturile”.

## 5 decembrie 2026, runda 7 (revizor nou, aceeași rulare)

Verdict: **etapa 3 ok** → `done`. Etapele 1, 2 și 5 nu au regresii.
- Regresia din runda 6 e reparată: „Plata instant;POPESCU ION;…” dă „POPESCU ION”, iar o corectură a chiriei îl mută doar pe el.
- Cardurile mascate cu X, Revolut `CARD_REFUND` și focusul merg.
- Pe 4 extrase noi (BT, BCR, ING, Revolut) au fost încercate 62 de corecturi. Nicio regulă nu s-a pierdut la reîncărcare și n-au apărut erori. Singurele coliziuni au fost între Bolt cursă și Bolt Food (vezi mai jos).
- Merge fără stocare, exportul are categoriile, nu face cereri în rețea după încărcare și nu are scroll la 375 px.

Sugestii:
- Bolt: „BOLT.EU/O/…” (curse) și „BOLT.EU/D/…” (mâncare) dădeau orașul („TALLINN EE”), iar Bolt Food ajungea la Transport;
- regula pentru tipul operației e largă când primul câmp conține chiar numele („Transfer catre POPESCU ION;chirie”);
- măștile cu cratimă.

## 5 decembrie 2026, runda 8 (revizor nou, aceeași rulare)

A verificat schimbarea făcută după runda 7: Bolt cursă și Bolt Food, regula mai strictă pentru tipul operației și măștile de card cu cratimă.

Verdict: **etapele 1, 2 și 3 ok**.
- Pe 40 de extrase fictive, comparate rând cu rând între versiunea veche și cea nouă, se schimbă doar rândurile Bolt: Bolt Food trece de la Transport la Restaurante.
- 61 de corecturi pe BT, BCR, ING și Revolut: niciuna nu mută alți comercianți, nicio regulă nu se pierde la reîncărcare, n-apar erori.
- Pagina merge fără stocare, exportul are categoriile, nu face cereri în rețea după încărcare și nu are scroll la 375 px.

Apoi constructorul a preluat trei sugestii mici, doar completări de liste, cu teste:
- un cod scurt urmat de „/” sau „*” (RRN/, OP/, AUT*, REF/, FT/) nu mai e luat drept marcă;
- cuvintele de produs ale cardului (electron, classic, gold, platinum, business, world, elite, star, forte) sunt generice;
- chei noi: „food bolt eu”, „transfer intern”, „alimentare cont”.

După ele, testele, cele 61 de corecturi și extrasele revizorilor dau aceleași rezultate.

**Toate etapele obligatorii sunt `done`.** Etapa 4 (PDF) rămâne opțională și așteaptă un extras exemplu.
