# HANDOFF – calendarul ortodox 2027

Făcut: etapa 1 (în review) – `generator.py` scrie `calendar-ortodox-2027.ics` cu sărbătorile mari, posturile și zilele de post de o zi; `python3 test_calendar.py` trece.

Următorul pas: etapa 2 – regimul fiecărei zile (miercuri/vineri, harți, dezlegări) în `regim.py`, cu `test_regim.py`. `generator.py` îl încarcă automat dacă există.

Context minim:
- Paștele se calculează (Meeus, iulian + 13 zile); testat pe 2024–2028.
- În 2027 Postul Sfinților Apostoli ține o singură zi (28.06).

Capcane:
- Evenimentele de toată ziua au `DTEND` exclusiv (ziua de după).
- Fără emoji în titluri; „†” (cruce roșie) e în regulă.
- Sursa borv.ro/calendar-2026.pdf e a Bisericii Ruse (stil vechi): **nu** o folosi pentru BOR.
