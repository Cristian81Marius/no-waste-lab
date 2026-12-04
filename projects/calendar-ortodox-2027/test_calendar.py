#!/usr/bin/env python3
"""Teste pentru calendarul ortodox. Rulează: python3 test_calendar.py"""
import sys
from datetime import date, datetime, timedelta

from icalendar import Calendar

import generator as g

ERORI = []


def egal(ce, avem, vrem):
    if avem != vrem:
        ERORI.append(f"{ce}: avem {avem}, trebuia {vrem}")


# Paștele ortodox, date cunoscute
for an, d in [(2024, date(2024, 5, 5)), (2025, date(2025, 4, 20)), (2026, date(2026, 4, 12)),
              (2027, date(2027, 5, 2)), (2028, date(2028, 4, 16))]:
    egal(f"Paști {an}", g.pasti(an), d)

# 2027: sărbătorile mobile
s = {t: d for d, t, _ in g.sarbatori(2027)}
egal("Florii 2027", s["Intrarea Domnului în Ierusalim (Floriile)"], date(2027, 4, 25))
egal("Înălțarea 2027", s["Înălțarea Domnului; Ziua Eroilor"], date(2027, 6, 10))
egal("Rusalii 2027", s["Pogorârea Duhului Sfânt (Rusaliile)"], date(2027, 6, 20))
egal("Duminica Ortodoxiei 2027", s["Duminica Ortodoxiei"], date(2027, 3, 21))
egal("Lăsatul secului de brânză 2027", s["Duminica izgonirii lui Adam din Rai (Lăsatul secului de brânză)"], date(2027, 3, 14))

# 2027: posturile
p = {t.split(" (")[0]: (a, b) for a, b, t in g.posturi(2027)}
egal("Postul Mare 2027", p["Postul Paștelui"], (date(2027, 3, 15), date(2027, 5, 1)))
egal("Postul Apostolilor 2027", p["Postul Sfinților Apostoli Petru și Pavel"], (date(2027, 6, 28), date(2027, 6, 28)))
egal("Postul Adormirii 2027", p["Postul Adormirii Maicii Domnului"], (date(2027, 8, 1), date(2027, 8, 14)))
egal("Postul Crăciunului 2027", p["Postul Nașterii Domnului"], (date(2027, 11, 15), date(2027, 12, 24)))

# 2026 (verificare încrucișată cu datele publicate: Postul Mare 23.02–11.04, Apostolii 8–28.06)
p26 = {t.split(" (")[0]: (a, b) for a, b, t in g.posturi(2026)}
egal("Postul Mare 2026", p26["Postul Paștelui"], (date(2026, 2, 23), date(2026, 4, 11)))
egal("Postul Apostolilor 2026", p26["Postul Sfinților Apostoli Petru și Pavel"], (date(2026, 6, 8), date(2026, 6, 28)))

# Fișierul .ics: se citește înapoi, UID unice, evenimente de toată ziua
cal = g.construieste(2027)
raw = cal.to_ical()
inapoi = Calendar.from_ical(raw)
evs = inapoi.walk("VEVENT")
uids = [str(e["uid"]) for e in evs]
egal("UID-uri unice", len(uids), len(set(uids)))
for e in evs:
    st, en = e["dtstart"].dt, e["dtend"].dt
    if type(st) is not date or type(en) is not date or en <= st:
        ERORI.append(f"eveniment greșit: {e['summary']} {st} {en}")
for e in evs:
    st = e["dtstamp"].dt
    if not (isinstance(st, datetime) and st.utcoffset() == timedelta(0)):
        ERORI.append(f"DTSTAMP trebuie să fie DATE-TIME în UTC: {e['summary']}")
        break
titluri = {str(e["summary"]) for e in evs}
for t in ["† Învierea Domnului (Sfintele Paști)", "† Nașterea Domnului (Crăciunul)",
          "Postul Paștelui (Postul Mare)", "Post: Ajunul Bobotezei"]:
    if t not in titluri:
        ERORI.append(f"lipsește evenimentul „{t}”")
if any(ord(ch) > 0xFFFF for t in titluri for ch in t):
    ERORI.append("titluri cu emoji")

# Etapa 2: regimul zilnic, dacă există
try:
    import regim
    import test_regim  # noqa: F401  (testele regimului, cu propria listă de erori)
    ERORI.extend(test_regim.ERORI)
except ImportError:
    pass

if ERORI:
    print("\n".join("EȘUAT: " + e for e in ERORI))
    sys.exit(1)
print(f"OK: toate testele trec ({len(evs)} evenimente în 2027).")
