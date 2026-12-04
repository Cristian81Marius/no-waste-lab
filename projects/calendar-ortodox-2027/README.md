# Calendarul ortodox 2027 în telefon

Fișierul **`calendar-ortodox-2027.ics`** pune în calendarul tău tot anul 2027, după calendarul Bisericii Ortodoxe Române (stil nou):

- **sărbătorile mari** (cu „†” = cruce roșie), fixe și mobile: Paștele pe **2 mai 2027**, Floriile pe 25 aprilie, Înălțarea pe 10 iunie, Rusaliile pe 20 iunie;
- **posturile**, ca evenimente pe mai multe zile: Postul Mare (15 martie – 1 mai), Postul Sfinților Apostoli (doar 28 iunie în 2027), Postul Adormirii (1–14 august), Postul Crăciunului (15 noiembrie – 24 decembrie);
- **zilele de post de o zi**: Ajunul Bobotezei, Tăierea capului Sf. Ioan, Înălțarea Sf. Cruci;
- **regimul zilei**: „Post” (miercurea și vinerea), „Harți (fără post)”, „Dezlegare la pește”, „Dezlegare la vin și untdelemn”, „Post negru”;
- **Săptămâna brânzei** (8–13 martie): fără carne.

În total sunt 182 de evenimente, toate „pe toată ziua”. Nu te arată ca ocupat în calendar.

## Cum îl imporți

**Google Calendar (de pe calculator; pe telefon nu se poate importa):**
1. Deschide calendar.google.com → rotița ⚙ → **Setări** → **Importă și exportă**.
2. Recomandat: creează întâi un calendar nou („Adaugă calendar” → „Creează un calendar nou”, de exemplu „Ortodox 2027”), ca să-l poți ascunde sau șterge dintr-un clic.
3. La **Importă**, alege fișierul `calendar-ortodox-2027.ics` și calendarul „Ortodox 2027”, apoi **Importă**.
4. După câteva minute apare și pe telefon, în aplicația Google Calendar.

**iPhone:**
1. În aplicația Calendar → **Calendare** → **Adaugă calendar** → „Ortodox 2027”.
2. Trimite-ți fișierul (pe email sau WhatsApp) și atinge-l.
3. **Adaugă tot** → alege calendarul „Ortodox 2027”.

**Android fără Google Calendar:** creează întâi în aplicația de calendar un calendar „Ortodox 2027”, apoi deschide fișierul din Descărcări și alege acel calendar. Sau importă-l prin Google Calendar, ca mai sus.

Dacă vrei să-l scoți, șterge calendarul „Ortodox 2027”. Celelalte calendare rămân neatinse.

## Cât de sigur e

Sărbătorile și posturile se calculează din data Paștelui. Testele verifică:
- Paștele pe 2024–2028;
- sărbătorile mobile și posturile pe 2027;
- Postul Mare și Postul Apostolilor pe 2026.

Dezlegările urmează rânduielile BOR. Testele (`test_regim.py`) le compară cu listele publicate:
- **2026:** toate cele 14 zile cu pește din Postul Crăciunului se potrivesc.
- **2027, după calendar-ortodox365.ro:** cu excepțiile de mai jos, se potrivesc zilele cu pește și cu vin și untdelemn din Postul Crăciunului, Postul Mare și Postul Adormirii, harții și postul de miercuri și vineri din ianuarie–martie și iulie.
- **Calendarul BOR din 2021,** anul „geamăn” cu 2027 (Paștele tot pe 2 mai, aceleași zile ale săptămânii): se potrivesc iunie, august, septembrie, 27 octombrie și 23 aprilie.

Unde sursele nu se potrivesc, am urmat calendarul BOR din 2021, iar unde nici el nu lămurește, varianta mai prudentă:
- **Postul Sfinților Apostoli 2027 începe pe 28 iunie și ține o zi.** Așa a fost și în 2021, cu aceeași dată a Paștelui. Două site-uri care îl dau 22–28 iunie greșesc. Săptămâna 21–26 iunie e harți: calendarul BOR 2025 scrie „(Harți)” la miercurea și vinerea de după Rusalii.
- **28 iunie (luni) și 30 iunie (miercuri):** post, fără dezlegare, ca în 2021.
- **23 aprilie (Sf. Gheorghe, în Postul Mare), 29 august și 14 septembrie:** dezlegare la vin și untdelemn, ca în 2021. Un site dă „post negru” pentru 29 august și 14 septembrie.
- **1 octombrie (Acoperământul, vineri):** pește. Calendarul BOR 2025 dă pește, cel din 2021 doar vin și untdelemn. Aici am ales varianta mai nouă, nu pe cea mai prudentă.
- **2 decembrie (joi):** pește. BOR 2021 dădea vin și untdelemn; din 2025 e pește (Sf. Paisie și Cleopa de la Sihăstria, canonizați în 2024), ca în calendar-ortodox365.ro.
- **3 decembrie (vineri):** post. BOR 2021 dădea vin și untdelemn; am păstrat varianta mai prudentă.
- **Sărbătorile care cad miercurea sau vinerea** primesc pește doar unde e verificat: Întâmpinarea, Nașterea Sf. Ioan, Sf. Petru și Pavel, Schimbarea la Față, Adormirea, Nașterea Maicii Domnului, Acoperământul, Intrarea în Biserică. Celelalte rămân zile de post.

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
