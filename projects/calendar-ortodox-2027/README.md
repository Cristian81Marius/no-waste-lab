# Calendarul ortodox 2027 în telefon

Fișierul **`calendar-ortodox-2027.ics`** pune în calendarul tău tot anul 2027, după calendarul Bisericii Ortodoxe Române (stil nou):

- **sărbătorile mari** (cu „†” = cruce roșie), fixe și mobile: Paștele pe **2 mai 2027**, Floriile pe 25 aprilie, Înălțarea pe 10 iunie, Rusaliile pe 20 iunie;
- **posturile**, ca evenimente pe mai multe zile: Postul Mare (15 martie – 1 mai), Postul Sfinților Apostoli (doar 28 iunie în 2027), Postul Adormirii (1–14 august), Postul Crăciunului (15 noiembrie – 24 decembrie);
- **zilele de post de o zi**: Ajunul Bobotezei, Tăierea capului Sf. Ioan, Înălțarea Sf. Cruci;
- **regimul zilei**: „Post” (miercurea și vinerea), „Harți (fără post)”, „Dezlegare la pește”, „Dezlegare la vin și untdelemn”, „Post negru”;
- **Săptămâna brânzei** (8–13 martie): fără carne.

În total sunt 180 de evenimente, toate „pe toată ziua”. Nu te arată ca ocupat în calendar.

## Cum îl imporți

**Google Calendar (de pe calculator; pe telefon nu se poate importa):**
1. Deschide calendar.google.com → rotița ⚙ → **Setări** → **Importă și exportă**.
2. Recomandat: creează întâi un calendar nou („Adaugă calendar” → „Creează un calendar nou”, de exemplu „Ortodox 2027”), ca să-l poți ascunde sau șterge dintr-un clic.
3. La **Importă**, alege fișierul `calendar-ortodox-2027.ics` și calendarul „Ortodox 2027”, apoi **Importă**.
4. După câteva minute apare și pe telefon, în aplicația Google Calendar.

**iPhone:** trimite-ți fișierul (email, WhatsApp sau Fișiere), atinge-l → **Adaugă tot** → alege calendarul.

**Android fără Google Calendar:** deschide fișierul din Descărcări și alege aplicația de calendar; sau importă-l prin Google Calendar, ca mai sus.

Dacă vrei să-l scoți: șterge calendarul „Ortodox 2027” din setări. Nu atinge celelalte calendare.

## Cât de sigur e

Sărbătorile și posturile se calculează din data Paștelui, iar testele le verifică pe 2024–2028.

Dezlegările urmează rânduielile BOR și sunt verificate automat (`test_regim.py`) pe listele publicate:
- toate cele 14 zile cu pește din Postul Crăciunului **2026** se potrivesc;
- pe **2027**, zilele cu pește și cu vin și untdelemn din Postul Crăciunului, Postul Mare și Postul Adormirii, harții și miercurile și vinerile de post se potrivesc cu calendar-ortodox365.ro.

Unde sursele nu se potrivesc, am ales **varianta mai prudentă (post)**:
- **Postul Sfinților Apostoli 2027.** Două site-uri îl dau 22–28 iunie. Regula BOR („începe în lunea de după Duminica Tuturor Sfinților”, aceeași care dă corect 8–28 iunie 2026) duce la **28 iunie** (o singură zi, pentru că Paștele e foarte târziu). Am păstrat regula. Săptămâna 21–26 iunie are deci post obișnuit miercurea și vinerea.
- **2 decembrie 2027** (joi): pește după calendar-ortodox365.ro, dar nu după calendar-romanesc.ro. Am pus pește, cum era și în 2025.
- **29 august și 14 septembrie**: o sursă spune post negru, alta vin și untdelemn. Rămân „Post”, fără dezlegare.
- **Sărbătorile din mijlocul săptămânii.** Dezlegarea la pește pentru o sărbătoare care cade miercurea sau vinerea e pusă doar unde e confirmată: Întâmpinarea, Nașterea Sf. Ioan, Sf. Petru și Pavel, Soborul Sf. Apostoli, Schimbarea la Față, Adormirea, Nașterea Maicii Domnului, Acoperământul, Intrarea în Biserică.

Pentru o zi anume, calendarul parohiei sau aplicația „Calendarul Ortodox” a Patriarhiei au ultimul cuvânt.

## Pentru alt an

```
pip install --break-system-packages icalendar
python3 generator.py 2028      # scrie calendar-ortodox-2028.ics
python3 test_calendar.py       # testele (pe 2026–2027)
```
Regulile sunt aceleași în fiecare an. Pentru alt an, compară dezlegările din Postul Crăciunului cu calendarul publicat, înainte să-l folosești.

## Fișiere

- `generator.py` – sărbătorile, posturile și scrierea fișierului `.ics`;
- `regim.py` – regulile de post și dezlegare pentru fiecare zi;
- `test_calendar.py`, `test_regim.py` – testele;
- `calendar-ortodox-2027.ics` – rezultatul.
