# Calendarul ortodox 2027 în telefon – brief

Idee: `calendar-ortodox-2027-1796418784007` · aprobată pe 4 decembrie 2026.

## Problema
Ca să știi dacă azi e post, dezlegare sau sărbătoare, cauți de fiecare dată într-un calendar separat. Calendarul din telefon (Google Calendar, iPhone) nu are aceste date.

## Pentru cine
Pentru Cristian și familia lui; opțional, mai târziu, pentru comunitatea Emaus.

## Valoarea
Un fișier `.ics` pe care îl imporți o singură dată și vezi tot anul 2027 direct în calendarul tău: sărbătorile mari, posturile, zilele de post de miercuri și vineri, harții și dezlegările.

## În scop
- Sărbătorile cu dată fixă (cruce roșie) și cele cu dată mobilă, calculate din Paștele ortodox (2 mai 2027).
- Cele patru posturi de durată și zilele de post de o zi (Ajunul Bobotezei, Tăierea capului Sf. Ioan, Înălțarea Sf. Cruci).
- Miercurile și vinerile de post, cu săptămânile fără post (harți).
- Dezlegările la pește, vin și untdelemn, după rânduielile din calendarul BOR.
- Instrucțiuni de import pentru Google Calendar, iPhone și Android.

## În afara scopului
- Toți sfinții zilei (calendarul complet cu cruce neagră). Pot veni într-o variantă ulterioară.
- Varianta pentru comunitatea Emaus, cu evenimentele ei.
- Abonament care se actualizează singur (URL public); e un fișier importat o dată.

## Cum arată „gata”
1. Fișierul `calendar-ortodox-2027.ics` trece validarea (biblioteca `icalendar` îl citește fără erori) și se importă în Google Calendar.
2. Datele-cheie sunt corecte și testate automat: Paști 2 mai, Florii 25 aprilie, Înălțarea 10 iunie, Rusalii 20 iunie, începutul Postului Mare 15 martie, Postul Crăciunului 15 noiembrie–24 decembrie.
3. Aceleași reguli, rulate pe 2026, se potrivesc cu calendarul BOR publicat pentru 2026 la posturi și dezlegări (diferențele rămase sunt explicate în README).
4. README cu pașii de import, scris simplu.

## Riscuri
- Calendarul BOR oficial pe 2027 s-ar putea să nu fie publicat încă; regulile se verifică pe 2026, apoi se aplică pe 2027.
- Unele dezlegări diferă de la o eparhie la alta sau sunt hotărâte anual; în README apare ce e sigur și ce e de verificat.
