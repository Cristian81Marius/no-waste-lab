# Plan – calendarul ortodox 2027

## [x] Etapa 1 – Sărbătorile și posturile 2027 în `.ics`
**Livrabil:** `generator.py` și `calendar-ortodox-2027.ics` cu sărbătorile mari (fixe și mobile), cele patru posturi (ca evenimente de mai multe zile) și zilele de post de o zi.
**Criterii de acceptare:**
- `python3 test_calendar.py` trece: Paști 2.05, Florii 25.04, Înălțarea 10.06, Rusalii 20.06, Postul Mare de la 15.03, Postul Adormirii 1–14.08, Postul Crăciunului 15.11–24.12;
- fișierul se citește cu `icalendar` fără erori și are UID-uri unice;
- evenimentele sunt pe toată ziua, cu titluri în română.

## [x] Etapa 2 – Miercuri, vineri, harți și dezlegări
**Livrabil:** în același `.ics`, fiecare zi cu regim special: „Post”, „Harți”, „Dezlegare la pește”, „Dezlegare la vin și untdelemn”.
**Criterii de acceptare:**
- regulile sunt scrise o singură dată, în cod, și rulează pentru orice an;
- rulate pe 2026, se potrivesc cu calendarul BOR 2026 la posturi, harți și dezlegările la pește (testul compară o listă de date extrase din calendarul publicat);
  - *Modificat la execuție (4.12.2026):* calendarul BOR 2026 complet nu e disponibil ca text. Verificarea se face pe lista publicată a zilelor cu pește din Postul Crăciunului 2026 și pe două calendare 2027 (`test_regim.py`).
- diferențele care rămân sunt trecute în README, cu motivul.

## [x] Etapa 3 – Predarea
**Livrabil:** `README.md` cu ce conține calendarul și pașii de import în Google Calendar, iPhone și Android; fișierul trimis utilizatorului.
**Criterii de acceptare:**
- README-ul are pașii de import în cel mult 5 rânduri pentru fiecare variantă;
- fișierul final trece toate testele.
