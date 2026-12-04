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
