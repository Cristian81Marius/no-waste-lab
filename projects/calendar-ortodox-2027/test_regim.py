"""Testele regimului zilnic, pe datele publicate. Se rulează din test_calendar.py.

Surse (consultate pe 4 decembrie 2026):
  [A] alba24.ro, „Patru zile consecutive cu dezlegare la pește în Postul Crăciunului 2026” – lista zilelor cu pește 2026.
  [B] calendar-ortodox365.ro, „Calendar creștin ortodox 2027” – etichetele zilnice pe 2027.
  [C] calendar-romanesc.ro, „Posturi 2027” – dezlegările pe 2027, după calendarul BOR.
  [D] alba24.ro, calendarul BOR 2021 lună cu lună (iunie, august, septembrie, octombrie, aprilie). 2021 e „geamănul”
      lui 2027: Paștele tot pe 2 mai, 1 ianuarie tot vineri, deci aceleași zile ale săptămânii.
Diferențele cunoscute dintre surse sunt în README.md.
"""
from datetime import date

from regim import PESTE, VIN, POST, HARTI, NEGRU, regim_zilnic

ERORI = []


def _set(an, eticheta, luna=None):
    return {d for d, e, _ in regim_zilnic(an) if e == eticheta and (luna is None or d.month in luna)}


def _zile(an, luna, zile):
    return {date(an, luna, z) for z in zile}


def compara(ce, avem, vrem):
    if avem != vrem:
        lipsa = sorted(vrem - avem)
        in_plus = sorted(avem - vrem)
        ERORI.append(f"{ce}: lipsesc {[d.strftime('%d.%m') for d in lipsa]}, în plus {[d.strftime('%d.%m') for d in in_plus]}")


# Postul Crăciunului 2026, pește [A]
compara("Pește, Postul Crăciunului 2026", _set(2026, PESTE, {11, 12}),
        _zile(2026, 11, [21, 22, 23, 28, 29, 30]) | _zile(2026, 12, [1, 3, 5, 6, 7, 12, 13, 19]))

# Postul Crăciunului 2027, pește [B] (și [C], care nu are 2.12)
compara("Pește, Postul Crăciunului 2027", _set(2027, PESTE, {11, 12}),
        _zile(2027, 11, [21, 23, 25, 27, 28, 30]) | _zile(2027, 12, [2, 4, 5, 6, 7, 9, 11, 12, 13, 18, 19]))
# … vin și untdelemn [B]
compara("Vin și untdelemn, Postul Crăciunului 2027", _set(2027, VIN, {11, 12}),
        _zile(2027, 11, [16, 18, 20]) | _zile(2027, 12, [14, 16, 21, 23]))

# Postul Mare 2027 [B]: vin și untdelemn sâmbăta, duminica, Joia Mare; pește la Buna Vestire și Florii.
# În plus față de [B]: Sf. Gheorghe (23.04, vineri), după BOR 2021 [D].
compara("Vin și untdelemn, Postul Mare 2027", _set(2027, VIN, {3, 4, 5}),
        _zile(2027, 3, [20, 21, 27, 28]) | _zile(2027, 4, [3, 4, 10, 11, 17, 18, 23, 24, 29]) | _zile(2027, 5, [1]))
compara("Pește, Postul Mare 2027", _set(2027, PESTE, {3, 4}), _zile(2027, 3, [25]) | _zile(2027, 4, [25]))

# Postul Adormirii 2027 [B][C][D] și Tăierea capului Sf. Ioan (29.08) [D]
compara("Vin și untdelemn, august 2027", _set(2027, VIN, {8}), _zile(2027, 8, [1, 7, 8, 14, 29]))

# Miercurea și vinerea între Duminica Tomii și Rusalii: pește [B][C]
compara("Pește miercuri/vineri, mai–iunie 2027", _set(2027, PESTE, {5, 6}) - _zile(2027, 6, [24]),
        _zile(2027, 5, [12, 14, 19, 21, 26, 28]) | _zile(2027, 6, [2, 4, 9, 11, 16, 18]))

# Harți: săptămâna Vameșului, Săptămâna Luminată, săptămâna de după Rusalii [D], după Crăciun [B][C]
compara("Harți 2027", _set(2027, HARTI),
        _zile(2027, 1, [1, 6]) | _zile(2027, 2, [24, 26]) | _zile(2027, 5, [5, 7]) | _zile(2027, 6, [23, 25])
        | _zile(2027, 12, [29, 31]))

# Miercurea și vinerea de post, ianuarie–martie și iulie 2027 [B]
compara("Post miercuri/vineri, ian.–mar. 2027", _set(2027, POST, {1, 2, 3}),
        _zile(2027, 1, [8, 13, 15, 20, 22, 27, 29]) | _zile(2027, 2, [3, 5, 10, 12, 17, 19]) | _zile(2027, 3, [3, 5]))
compara("Post miercuri/vineri, iulie 2027", _set(2027, POST, {7}),
        _zile(2027, 7, [2, 7, 9, 14, 16, 21, 23, 28, 30]))
# Iunie 2027 după BOR 2021 [D]: Postul Apostolilor începe pe 28 (luni, fără dezlegare); 30 (miercuri) e post
compara("Post, iunie 2027", _set(2027, POST, {6}), _zile(2027, 6, [30]))
for d in (date(2027, 6, 28),):
    if any(x == d for x, _, _ in regim_zilnic(2027)):
        ERORI.append("28.06.2027 nu trebuie să aibă dezlegare (luni în Postul Apostolilor)")

# Septembrie–octombrie 2027 după BOR 2021 [D]
compara("Post, septembrie 2027", _set(2027, POST, {9}), _zile(2027, 9, [1, 3, 10, 15, 17, 22, 24, 29]))
if date(2027, 10, 27) not in _set(2027, POST):
    ERORI.append("27.10.2027 (miercuri) trebuie să fie post [D]")
# Zilele de post de o zi cu vin și untdelemn și Sf. Gheorghe în Postul Mare [D]
for d in (date(2027, 8, 29), date(2027, 9, 14), date(2027, 4, 23)):
    if d not in _set(2027, VIN):
        ERORI.append(f"{d.strftime('%d.%m.%Y')} trebuie să aibă dezlegare la vin și untdelemn [D]")

# Sărbători miercurea/vinerea cu pește [B]: Nașterea Maicii Domnului, Acoperământul
for d in (date(2027, 9, 8), date(2027, 10, 1)):
    if d not in _set(2027, PESTE):
        ERORI.append(f"lipsește peștele pe {d.strftime('%d.%m.%Y')}")

# Post negru: Vinerea Mare și Ajunul Crăciunului [B]
compara("Post negru 2027", _set(2027, NEGRU), {date(2027, 4, 30), date(2027, 12, 24)})
