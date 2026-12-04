# HANDOFF – calendarul ortodox 2027

Făcut (toate etapele, în review): `generator.py` + `regim.py` scriu `calendar-ortodox-2027.ics` (180 de evenimente); `python3 test_calendar.py` trece; README cu importul și cu diferențele dintre surse.

Următorul pas: revizorul verifică etapele 1–3 față de `plan.md`. Dacă e ok, proiectul trece la utilizator (`in_review`).

Context minim:
- Paștele se calculează (Meeus, iulian + 13 zile); testat pe 2024–2028.
- În 2027 Postul Sfinților Apostoli ține o singură zi (28.06), după regula BOR. Două site-uri dau 22–28.06; e notat în README.
- Când sursele nu se potrivesc, se alege varianta mai prudentă (post).

Capcane:
- Evenimentele de toată ziua au `DTEND` exclusiv (ziua de după).
- Fără emoji în titluri; „†” (cruce roșie) e în regulă.
- borv.ro/calendar-2026.pdf e al Bisericii Ruse (stil vechi): **nu** îl folosi pentru BOR.
