# HANDOFF – calendarul ortodox 2027

Gata: toate cele 3 etape sunt închise după două runde de review (vezi `review.md`). `generator.py` și `regim.py` scriu `calendar-ortodox-2027.ics` (182 de evenimente), iar `python3 test_calendar.py` trece.

Următorul pas: niciunul. Proiectul e la utilizator (`in_review`), care importă fișierul și îl trece în `gata`.

Dacă se cere o continuare:
- alt an: `python3 generator.py 2028`, apoi compari dezlegările din Postul Crăciunului cu calendarul publicat;
- varianta pentru comunitatea Emaus (evenimentele ei) sau toți sfinții zilei (în afara scopului acum).

Context:
- Regula pentru dezlegări: urmăm calendarul BOR din 2021 (an geamăn cu 2027), apoi pe cel mai nou (2025); unde sursele nu lămuresc, varianta mai prudentă.
- Postul Sfinților Apostoli 2027 ține doar 28.06, confirmat de BOR 2021.

Capcane:
- `DTSTAMP` trebuie să fie DATE-TIME UTC, altfel unele aplicații refuză fișierul.
- borv.ro/calendar-2026.pdf e al Bisericii Ruse (stil vechi): **nu** îl folosi.
- Cele 3 fișiere `.pyc` urmărite în git au rămas, pentru că ștergerea lor a fost refuzată de permisiuni. Sunt inofensive.
