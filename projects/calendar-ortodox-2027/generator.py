#!/usr/bin/env python3
"""Calendarul ortodox (BOR, stil nou) ca fișier .ics.

Folosire:
    python3 generator.py            # scrie calendar-ortodox-2027.ics
    python3 generator.py 2028       # alt an -> calendar-ortodox-2028.ics

Ce conține:
  - sărbătorile mari cu dată fixă și cele cu dată mobilă (calculate din Paștele ortodox);
  - cele patru posturi de durată, ca evenimente de mai multe zile;
  - zilele de post de o zi (Ajunul Bobotezei, Tăierea capului Sf. Ioan, Înălțarea Sf. Cruci, Vinerea Mare);
  - regimul fiecărei zile (etapa 2): miercuri și vineri de post, harți, dezlegări.
"""
import sys
from datetime import date, datetime, timedelta, timezone

from icalendar import Calendar, Event


# ---------------------------------------------------------------- Paștele

def pasti(an: int) -> date:
    """Paștele ortodox (algoritmul lui Meeus, calendar iulian), în calendarul gregorian.

    Diferența iulian–gregorian e de 13 zile între 1900 și 2099.
    """
    if not 1900 <= an <= 2099:
        raise ValueError("Calculul e valabil între 1900 și 2099")
    a, b, c = an % 4, an % 7, an % 19
    d = (19 * c + 15) % 30
    e = (2 * a + 4 * b - d + 34) % 7
    luna = (d + e + 114) // 31
    zi = (d + e + 114) % 31 + 1
    return date(an, luna, zi) + timedelta(days=13)


# ---------------------------------------------------------------- Sărbători

# Sărbătorile mari cu dată fixă (cruce roșie în calendarul BOR). Lista nu e completă:
# cuprinde praznicele împărătești, praznicele Maicii Domnului și sfinții cei mai cunoscuți.
SARBATORI_FIXE = [
    (1, 1, "Tăierea împrejur a Domnului; Sf. Vasile cel Mare"),
    (1, 6, "Botezul Domnului (Boboteaza)"),
    (1, 7, "Soborul Sf. Ioan Botezătorul"),
    (1, 30, "Sfinții Trei Ierarhi: Vasile, Grigorie și Ioan"),
    (2, 2, "Întâmpinarea Domnului"),
    (2, 24, "Întâia și a doua aflare a capului Sf. Ioan Botezătorul"),
    (3, 9, "Sfinții 40 de Mucenici din Sevastia"),
    (3, 25, "Buna Vestire"),
    (4, 23, "Sf. Mare Mucenic Gheorghe"),
    (5, 8, "Sf. Apostol și Evanghelist Ioan"),
    (5, 21, "Sf. Împărați Constantin și Elena"),
    (6, 24, "Nașterea Sf. Ioan Botezătorul (Sânzienele)"),
    (6, 29, "Sf. Apostoli Petru și Pavel"),
    (7, 20, "Sf. Proroc Ilie Tesviteanul"),
    (8, 6, "Schimbarea la Față a Domnului"),
    (8, 15, "Adormirea Maicii Domnului"),
    (8, 29, "Tăierea capului Sf. Ioan Botezătorul"),
    (9, 8, "Nașterea Maicii Domnului"),
    (9, 14, "Înălțarea Sfintei Cruci"),
    (10, 1, "Acoperământul Maicii Domnului"),
    (10, 14, "Sf. Cuvioasă Parascheva"),
    (10, 26, "Sf. Mare Mucenic Dimitrie, Izvorâtorul de mir"),
    (10, 27, "Sf. Cuvios Dimitrie cel Nou, ocrotitorul Bucureștilor"),
    (11, 8, "Soborul Sf. Arhangheli Mihail și Gavriil"),
    (11, 13, "Sf. Ioan Gură de Aur"),
    (11, 21, "Intrarea în Biserică a Maicii Domnului"),
    (11, 30, "Sf. Apostol Andrei, ocrotitorul României"),
    (12, 6, "Sf. Ierarh Nicolae"),
    (12, 12, "Sf. Ierarh Spiridon"),
    (12, 25, "Nașterea Domnului (Crăciunul)"),
    (12, 26, "Soborul Maicii Domnului (a doua zi de Crăciun)"),
    (12, 27, "Sf. Arhidiacon Ștefan (a treia zi de Crăciun)"),
]

# Sărbătorile cu dată mobilă: (zile față de Paști, titlu, cruce roșie?)
SARBATORI_MOBILE = [
    (-70, "Duminica Vameșului și a Fariseului", False),
    (-63, "Duminica Fiului Risipitor", False),
    (-57, "Moșii de iarnă (pomenirea morților)", False),
    (-56, "Duminica Înfricoșătoarei Judecăți (Lăsatul secului de carne)", False),
    (-49, "Duminica izgonirii lui Adam din Rai (Lăsatul secului de brânză)", False),
    (-42, "Duminica Ortodoxiei", False),
    (-8, "Sâmbăta lui Lazăr", False),
    (-7, "Intrarea Domnului în Ierusalim (Floriile)", True),
    (-2, "Vinerea Mare (Deniile; zi aliturgică)", True),
    (0, "Învierea Domnului (Sfintele Paști)", True),
    (1, "A doua zi de Paști", True),
    (2, "A treia zi de Paști", True),
    (5, "Izvorul Tămăduirii", True),
    (7, "Duminica Tomii", False),
    (39, "Înălțarea Domnului; Ziua Eroilor", True),
    (48, "Moșii de vară (pomenirea morților)", False),
    (49, "Pogorârea Duhului Sfânt (Rusaliile)", True),
    (50, "Sfânta Treime (a doua zi de Rusalii)", True),
    (56, "Duminica Tuturor Sfinților", False),
    (63, "Duminica Sfinților Români", True),
]


def sarbatori(an: int):
    """Lista (data, titlu, cruce_rosie), sortată după dată."""
    p = pasti(an)
    out = [(date(an, l, z), t, True) for l, z, t in SARBATORI_FIXE]
    out += [(p + timedelta(days=k), t, r) for k, t, r in SARBATORI_MOBILE]
    return sorted(out)


# ---------------------------------------------------------------- Posturi

def posturi(an: int):
    """Posturile de durată: (început, sfârșit inclusiv, titlu)."""
    p = pasti(an)
    tuturor_sfintilor = p + timedelta(days=56)
    out = [
        (p - timedelta(days=48), p - timedelta(days=1), "Postul Paștelui (Postul Mare)"),
        (tuturor_sfintilor + timedelta(days=1), date(an, 6, 28), "Postul Sfinților Apostoli Petru și Pavel"),
        (date(an, 8, 1), date(an, 8, 14), "Postul Adormirii Maicii Domnului"),
        (date(an, 11, 15), date(an, 12, 24), "Postul Nașterii Domnului (Postul Crăciunului)"),
    ]
    # În anii cu Paștele foarte târziu, Postul Apostolilor poate lipsi.
    return [x for x in out if x[0] <= x[1]]


def zile_post_unice(an: int):
    """Zilele de post de o zi, în afara posturilor de durată: (data, titlu)."""
    return [
        (date(an, 1, 5), "Ajunul Bobotezei: zi de post"),
        (date(an, 8, 29), "Tăierea capului Sf. Ioan Botezătorul: zi de post"),
        (date(an, 9, 14), "Înălțarea Sfintei Cruci: zi de post"),
    ]


# ---------------------------------------------------------------- .ics

def _eveniment(cal, start, end_inclusiv, titlu, descriere, uid):
    ev = Event()
    ev.add("uid", uid)
    ev.add("summary", titlu)
    ev.add("dtstart", start)
    ev.add("dtend", end_inclusiv + timedelta(days=1))  # DTEND e exclusiv la evenimentele de toată ziua
    ev.add("dtstamp", datetime(start.year - 1, 12, 1, tzinfo=timezone.utc))  # RFC 5545: DATE-TIME în UTC
    ev.add("transp", "TRANSPARENT")  # nu te arată „ocupat”
    if descriere:
        ev.add("description", descriere)
    cal.add_component(ev)


def _slug(text):
    tabel = str.maketrans("ăâîșțşţĂÂÎȘȚ", "aaistst" + "AAIST")
    s = text.translate(tabel).lower()
    return "".join(ch if ch.isalnum() else "-" for ch in s).strip("-")[:40]


def construieste(an: int, cu_regim_zilnic: bool = True) -> Calendar:
    cal = Calendar()
    cal.add("prodid", "-//No waste//Calendar ortodox//RO")
    cal.add("version", "2.0")
    cal.add("calscale", "GREGORIAN")
    cal.add("x-wr-calname", f"Calendar ortodox {an}")
    cal.add("x-wr-caldesc", "Sărbătorile, posturile și dezlegările din calendarul BOR (stil nou).")
    cal.add("x-wr-timezone", "Europe/Bucharest")

    for d, titlu, rosie in sarbatori(an):
        _eveniment(cal, d, d, ("† " if rosie else "") + titlu, "", f"{d.isoformat()}-{_slug(titlu)}@calendar-ortodox")

    for s, e, titlu in posturi(an):
        zile = (e - s).days + 1
        descr = f"{s.strftime('%d.%m')} – {e.strftime('%d.%m.%Y')} ({zile} {'zi' if zile == 1 else 'zile'})."
        _eveniment(cal, s, e, titlu, descr, f"{s.isoformat()}-{_slug(titlu)}@calendar-ortodox")

    for d, titlu in zile_post_unice(an):
        _eveniment(cal, d, d, "Post: " + titlu.split(":")[0], "Zi de post de o zi.", f"{d.isoformat()}-post-{_slug(titlu)}@calendar-ortodox")

    if cu_regim_zilnic:
        try:
            import regim  # etapa 2
        except ImportError:
            regim = None
        if regim:
            for d, eticheta, descriere in regim.regim_zilnic(an):
                _eveniment(cal, d, d, eticheta, descriere, f"{d.isoformat()}-regim@calendar-ortodox")
            for a, b, titlu, descriere in regim.evenimente_extra(an):
                _eveniment(cal, a, b, titlu, descriere, f"{a.isoformat()}-{_slug(titlu)}@calendar-ortodox")
    return cal


def main():
    an = int(sys.argv[1]) if len(sys.argv) > 1 else 2027
    cal = construieste(an)
    nume = f"calendar-ortodox-{an}.ics"
    with open(nume, "wb") as f:
        f.write(cal.to_ical())
    print(f"Am scris {nume}: {len(cal.walk('VEVENT'))} evenimente; Paștele pe {pasti(an).strftime('%d.%m.%Y')}.")


if __name__ == "__main__":
    main()
