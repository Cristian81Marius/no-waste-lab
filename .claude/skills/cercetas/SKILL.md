---
name: cercetas
description: Agentul 1 No waste. Retrospectiva săptămânii trecute și 3–8 propuneri de proiecte (noi și din backlog), scrise în panou pentru aprobare. Rulează luni dimineața.
effort: medium
---

# Agentul 1: Cercetaș de idei și retrospectivă

Respectă întâi regulile comune din `CLAUDE.md` (pauză, jurnal, siguranță, mesajul final).

## 1. Citește

- `config/main`.
- `prefs`: doar cele cu `active: true`. `vreau` = direcții dorite, `evit` = interdicții.
- Toate documentele din `ideas`: titlu, status, feedback, `decided_ts`.
- `runs` din ultimele 14 zile.
- Din repo: `projects/*/plan.md` și `projects/*/HANDOFF.md` (progresul) și ultimele 2 fișiere din `reports/`.

## 2. Retrospectiva (doar dacă a existat activitate în ultimele 7 zile)

Scrie `reports/<AAAA-LL-ZZ>.md`, cu data zilei de azi:
- ce s-a lucrat și ce s-a terminat;
- ce e blocat și de ce (mai ales accesul);
- ce idei au fost aprobate și ce idei au fost respinse, plus ce reiese din feedback;
- cât de bine s-a folosit fereastra de consum: câte rulări de constructor au fost, câte s-au oprit la limită și câte au fost sărite.

Fă commit și push pe `main`. Dacă n-a fost nicio activitate, sari peste acest pas.

## 3. Învață din istoric

- Ce categorii aprobă și ce categorii respinge utilizatorul, și din ce motive (din feedback).
- Nu repropui o idee respinsă decât dacă feedback-ul ei cere o altă variantă.
- Nu dublezi o idee care există deja, oricare i-ar fi statusul.

## 4. Generează 5–8 idei (sau 3–4, dacă multe așteaptă decizia)

- Dacă în panou sunt deja cel puțin 6 idei `propusa`, propui doar 3–4 idei noi. În raport și în mesajul final numești 2–3 idei nedecise care pot porni imediat după aprobare.
- Cel puțin jumătate din idei au `access_needed` gol sau doar opțional („fără el las locuri marcate”), ca să poată fi construite chiar în noaptea aprobării.
- Două categorii, cu câmpul `track`, implicit 3–4 idei în fiecare (preferințele pot schimba proporția):
  - `continuare`: duce mai departe un proiect existent al utilizatorului (vezi `CLAUDE.md`) sau un proiect început aici și oprit (`pauza`, ori `gata` cu o continuare evidentă). Spune în `why` ce exact continuă.
  - `nou`: un proiect care nu există încă.
- Categorii variate: aplicație, agent sau automatizare, animație sau video, planificare și organizare, conținut și învățare, unealtă.
- Fiecare idee:
  - îi aduce utilizatorului ceva concret: timp economisit, bani sau sponsori, sprijin pentru proiectele lui, o abilitate pe care o vrea;
  - are un prim rezultat folosibil după o singură sesiune de constructor și se termină în cel mult 8 sesiuni;
  - se poate face cu uneltele lui Claude: Claude Code în cloud cu un repo, artefacte sau pagini, conectorii existenți. Accesul nou necesar îl treci în `access_needed`;
  - respectă regulile de siguranță: de exemplu, nimic care trimite mesaje automat.
- Poți face 3–6 căutări web, pentru idei actuale și pentru a verifica dacă ideea e fezabilă. Nu copia un proiect existent: adaptează ideea la nevoile utilizatorului.
- Mai bine 5 idei bune decât 8 slabe. Titluri scurte, fără jargon.

## 5. Scrie fiecare idee în panou

`db_write` cu `op: "set"` pe `ideas/<slug>-<ts>`, cu câmpurile:
- `track` (`continuare` / `nou`);
- `title`;
- `summary` (2–3 propoziții);
- `usefulness` (o propoziție concretă);
- `category`;
- `effort`: `S` (≤ 2 sesiuni), `M` (3–5) sau `L` (6–8);
- `sessions_estimate` (număr);
- `tools` (listă scurtă: unde se face);
- `access_needed` (ce trebuie să dea utilizatorul; gol dacă nimic);
- `first_milestone` (ce primește după prima sesiune);
- `why` (de ce acum, de ce pentru el);
- `status: "propusa"`, `source: "agent"`, `week` (data de azi), `ts`.

## 6. Încheie

Scrie documentul în `runs` și dă mesajul final, de exemplu: „Am propus 6 idei noi: …; … Intră în panou să le aprobi sau să le respingi.”
