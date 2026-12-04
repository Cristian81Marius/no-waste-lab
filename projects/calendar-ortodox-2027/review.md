# Review – calendarul ortodox 2027

## 4 decembrie 2026, runda 1 (revizor separat)

Verdict: **probleme** la toate cele 3 etape.

- Etapa 1: `DTSTAMP` era DATE, nu DATE-TIME UTC (RFC 5545), iar `vobject` refuza fișierul. În commit intraseră fișiere `__pycache__`.
- Etapa 2: luni 28.06 primea greșit vin și untdelemn; miercuri 30.06 primea pește neconfirmat. Comparat cu calendarul BOR 2021 (an geamăn cu 2027), lipseau dezlegările la vin și untdelemn de pe 23.04, 29.08 și 14.09.
- Etapa 3: README-ul promitea mai mult decât verificau testele. La iPhone și Android lipsea pasul cu calendarul separat.

Reparat de constructor în aceeași sesiune:
- `DTSTAMP` e acum UTC, cu test; `vobject` citește toate cele 182 de evenimente;
- `.gitignore` pentru `__pycache__`. Cele 3 fișiere `.pyc` deja urmărite rămân în git: scoaterea lor a fost refuzată de permisiunile sesiunii. Sunt inofensive;
- Postul Apostolilor: lunea fără dezlegare; 30.06 scos din lista cu pește;
- dezlegări la vin și untdelemn pe 23.04 (Sf. Gheorghe în Postul Mare), 29.08 și 14.09;
- verificat direct în BOR 2021 că postul a început pe 28.06 și că miercurea și vinerea din săptămâna de după Rusalii n-au post. Săptămâna devine harți;
- teste noi pe BOR 2021 (iunie, august, septembrie, 27.10, 23.04);
- README rescris: ce e testat exact, diferențele dintre surse, pașii pentru iPhone și Android.

## 4 decembrie 2026, runda 2 (același revizor, pe commit-ul 8848c88)

Verdict: **ok** la toate cele 3 etape.

- Etapa 1: testele trec, iar `DTSTAMP` e `20261201T000000Z` la toate cele 182 de evenimente. Fișierul se citește cu `vobject` și cu `ics`.
- Etapa 2: zilele s-au schimbat exact cum a cerut runda 1. Calculat pe 2021, codul dă ce scrie în calendarul BOR 2021. Harții de după Rusalii au fost confirmați independent în BOR 2025 (11 și 13.06.2025). Postul Crăciunului se potrivește zi cu zi cu BOR 2021, cu două abateri explicate: 2.12 și 3.12.
- Etapa 3: pașii de import încap în limite, iar afirmațiile din README corespund testelor. Retușurile de text propuse au fost făcute.
