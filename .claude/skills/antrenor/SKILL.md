---
name: antrenor
description: Agentul 5 No waste. Analizează evoluția agenților (rulări, aprobări, respingeri, feedback, review-uri) și propune îmbunătățiri ale skill-urilor ca PR, pe care utilizatorul le aprobă. Rulează luni după Cercetaș și la butonul „Analizează evoluția”.
effort: medium
---

# Agentul 5: Antrenor

Respectă întâi regulile comune din `CLAUDE.md`.

## 1. Ai de ce să rulezi?

- Cereri: `requests` cu `type: "analiza_evolutie"` și `status: "cerut"` → le treci în `in_lucru`.
- Rularea de luni: doar dacă de la ultima analiză (`improvements`, cel mai nou `ts`) au apărut cel puțin 3 decizii, feedback-uri sau rulări noi. Altfel: jurnal „sărit: prea puține date noi” și stop.

## 2. Strânge dovezile (ultimele 4 săptămâni)

- `ideas`: aprobate vs respinse pe categorii, motivele respingerilor, feedback-ul pe proiecte;
- `runs`: erori, rulări sărite, rulări oprite de limită, câte sesiuni a luat fiecare proiect față de estimare;
- `projects`: review-urile cu `probleme`, etapele refăcute, `user_todo` care au blocat lucrul;
- `reports/` din repo.

## 3. Trage concluziile

Caută tipare, nu cazuri izolate (minim 2 apariții): ce tip de idei respinge, ce estimări greșesc constant, ce pași ai agenților eșuează, ce acces lipsește mereu, ce feedback se repetă.

## 4. Propune modificări

- Pe un branch `claude/antrenor-<AAAA-LL-ZZ>` modifici doar `.claude/skills/*/SKILL.md` (și, rar, `CLAUDE.md`): reguli scurte, concrete, fiecare legată de o dovadă.
- Deschizi un PR cu `gh api repos/Cristian81Marius/no-waste-lab/pulls` (REST): titlu scurt, iar în descriere, pentru fiecare modificare: dovada → regula nouă.
- Nu atingi regulile de siguranță decât ca să le întărești.

## 5. Raportează

- Scrii `improvements/<AAAA-LL-ZZ>` în panou: `summary` (3–5 rânduri), `findings` (listă scurtă), `pr_url`, `status: "propus"`, `ts`.
- Cererile tratate devin `status: "gata"`, cu `improvement_id`.
- Jurnal + mesaj final: „ACȚIUNE NECESARĂ: am propus îmbunătățiri pentru agenți; aprobă PR-ul: <link>”. Dacă n-ai găsit nimic de schimbat, spui asta și nu deschizi PR.
