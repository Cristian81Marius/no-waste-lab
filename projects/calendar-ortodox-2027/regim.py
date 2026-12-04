"""Regimul de post al fiecărei zile (BOR, stil nou).

regim_zilnic(an) întoarce o listă (data, eticheta, descriere) doar pentru zilele cu ceva de spus:
  - „Post”, pentru miercurile și vinerile de post din afara posturilor de durată;
  - „Harți (fără post)”, pentru miercurile și vinerile din săptămânile fără post;
  - „Dezlegare la pește” / „Dezlegare la vin și untdelemn”, în posturi și la sărbători;
  - „Post negru”, în Vinerea Mare și în Ajunul Crăciunului.
Zilele obișnuite din posturile de durată nu primesc etichetă: postul se vede din evenimentul postului.

Principiu: când sursele nu se potrivesc, urmăm calendarul BOR din 2021 (an „geamăn” cu 2027: Paștele tot pe
2 mai, aceleași zile ale săptămânii); unde nici el nu lămurește, alegem varianta mai prudentă (post).
Regulile sunt verificate pe 2021, 2026 și 2027 (vezi test_regim.py și README.md).
"""
from datetime import date, timedelta

from generator import pasti, posturi, zile_post_unice

LUNI, MARTI, MIERCURI, JOI, VINERI, SAMBATA, DUMINICA = range(7)

PESTE = "Dezlegare la pește"
VIN = "Dezlegare la vin și untdelemn"
POST = "Post"
HARTI = "Harți (fără post)"
NEGRU = "Post negru"

DESCRIERI = {
    PESTE: "Se poate mânca pește, cu untdelemn și vin. Fără carne, lactate și ouă.",
    VIN: "Mâncare de post gătită cu untdelemn; se poate bea vin. Fără pește.",
    POST: "Zi de post: fără carne, lactate și ouă.",
    HARTI: "Săptămână fără post: miercurea și vinerea nu se postește.",
    NEGRU: "Post aspru: după tradiție, nu se mănâncă nimic sau doar foarte puțin, spre seară.",
}

# Sărbători care aduc dezlegare la pește când cad miercurea sau vinerea, în afara posturilor.
# Lista e prudentă: doar praznicele și zilele verificate în calendarele 2026–2027.
PESTE_MIERCURI_VINERI = {(2, 2), (6, 24), (6, 29), (8, 6), (8, 15), (9, 8), (10, 1), (11, 21)}

# Zilele de post de o zi cu dezlegare la vin și untdelemn (BOR 2021).
VIN_POST_DE_O_ZI = {(8, 29), (9, 14)}

# Postul Crăciunului: sărbători cu dezlegare la pește în orice zi a săptămânii.
CRACIUN_PESTE_ORICE_ZI = {(11, 21), (11, 30), (12, 6)}
# … și sărbători cu dezlegare la pește doar dacă nu cad miercurea sau vinerea.
CRACIUN_PESTE_FARA_MIE_VIN = {(11, 23), (11, 25), (12, 1), (12, 2), (12, 3), (12, 4), (12, 7),
                              (12, 9), (12, 12), (12, 13), (12, 18)}


def _interval(a, b):
    d = a
    while d <= b:
        yield d
        d += timedelta(days=1)


def saptamani_harti(an):
    """Intervalele fără post miercurea și vinerea (inclusiv capetele)."""
    p = pasti(an)
    vames = p - timedelta(days=70)
    return [
        (date(an, 1, 1), date(an, 1, 4)),              # de la Crăciun (anul trecut) până la Ajunul Bobotezei
        (vames + timedelta(days=1), vames + timedelta(days=6)),   # săptămâna Vameșului și a Fariseului
        (p + timedelta(days=1), p + timedelta(days=6)),           # Săptămâna Luminată
        (p + timedelta(days=50), p + timedelta(days=55)),         # săptămâna de după Rusalii (BOR 2021)
        (date(an, 12, 25), date(an, 12, 31)),          # de la Crăciun până la Ajunul Bobotezei (anul următor)
    ]


def saptamana_branzei(an):
    """Săptămâna brânzei (lăsatul secului de carne → lăsatul secului de brânză): fără carne, fără post miercuri/vineri."""
    p = pasti(an)
    return p - timedelta(days=55), p - timedelta(days=50)


def _regim_post_mare(d, p):
    if d == p - timedelta(days=2):
        return NEGRU
    if d == date(d.year, 3, 25):
        return PESTE if d < p - timedelta(days=7) else VIN   # în Săptămâna Mare devine doar vin și untdelemn
    if d == p - timedelta(days=7):
        return PESTE                                          # Floriile
    if d == p - timedelta(days=3):
        return VIN                                            # Joia Mare
    if (d.month, d.day) == (4, 23) and d < p - timedelta(days=7):
        return VIN                                            # Sf. Gheorghe în Postul Mare (BOR 2021)
    if d.weekday() in (SAMBATA, DUMINICA):
        return VIN
    return None


def _regim_craciun(d):
    md = (d.month, d.day)
    if md == (12, 24):
        return NEGRU
    wd = d.weekday()
    if md in CRACIUN_PESTE_ORICE_ZI:
        return PESTE
    if md in CRACIUN_PESTE_FARA_MIE_VIN and wd not in (MIERCURI, VINERI):
        return PESTE
    if wd in (SAMBATA, DUMINICA) and date(d.year, 11, 21) <= d <= date(d.year, 12, 19):
        return PESTE
    if wd in (MARTI, JOI, SAMBATA, DUMINICA):
        return VIN
    return None


def _regim_adormire(d):
    if (d.month, d.day) == (8, 6):
        return PESTE
    if d.weekday() in (SAMBATA, DUMINICA):
        return VIN
    return None


def _regim_apostoli(d):
    if (d.month, d.day) == (6, 24):
        return PESTE
    wd = d.weekday()
    if wd in (SAMBATA, DUMINICA):
        return PESTE
    if wd in (MARTI, JOI):
        return VIN                                            # lunea, miercurea și vinerea: fără untdelemn
    return None


def regim_zilnic(an):
    p = pasti(an)
    toma, rusalii = p + timedelta(days=7), p + timedelta(days=49)
    harti = saptamani_harti(an)
    br_a, br_b = saptamana_branzei(an)
    unice = {d for d, _ in zile_post_unice(an)}   # au deja eveniment de post în generator

    in_post = {}
    for a, b, titlu in posturi(an):
        for d in _interval(a, b):
            in_post[d] = titlu

    out = []
    for d in _interval(date(an, 1, 1), date(an, 12, 31)):
        md, wd = (d.month, d.day), d.weekday()
        eticheta = None
        if d in in_post:
            t = in_post[d]
            if t.startswith("Postul Paștelui"):
                eticheta = _regim_post_mare(d, p)
            elif t.startswith("Postul Nașterii"):
                eticheta = _regim_craciun(d)
            elif t.startswith("Postul Adormirii"):
                eticheta = _regim_adormire(d)
            elif t.startswith("Postul Sfinților Apostoli"):
                eticheta = _regim_apostoli(d)
        elif d in unice:
            eticheta = VIN if md in VIN_POST_DE_O_ZI else None
        elif wd in (MIERCURI, VINERI):
            if any(a <= d <= b for a, b in harti):
                eticheta = HARTI
            elif md == (1, 6):
                eticheta = HARTI                 # Boboteaza miercurea sau vinerea: dezlegare la toate
            elif br_a <= d <= br_b:
                eticheta = None                  # săptămâna brânzei are propriul eveniment
            elif toma < d < rusalii:
                eticheta = PESTE                 # între Duminica Tomii și Rusalii
            elif md in PESTE_MIERCURI_VINERI:
                eticheta = PESTE
            else:
                eticheta = POST
        if eticheta:
            out.append((d, eticheta, DESCRIERI[eticheta]))
    return out


def evenimente_extra(an):
    """Evenimente de mai multe zile pentru regim: săptămâna brânzei."""
    a, b = saptamana_branzei(an)
    return [(a, b, "Săptămâna brânzei: fără carne",
             "Se mănâncă lactate, ouă și pește, dar nu carne, inclusiv miercurea și vinerea.")]
