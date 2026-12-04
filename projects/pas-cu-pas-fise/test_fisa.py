#!/usr/bin/env python3
"""Teste pentru fisa.py, pe date FICTIVE. Rulează: python3 test_fisa.py [--pdf]"""
import json
import os
import subprocess
import sys
import tempfile
from datetime import date

import fisa

ERORI = []
AICI = os.path.dirname(os.path.abspath(__file__))
dj = json.load(open(os.path.join(AICI, "date_test.json"), encoding="utf-8"))


def egal(ce, avem, vrem):
    if avem != vrem:
        ERORI.append(f"{ce}: avem {avem!r}, trebuia {vrem!r}")


# Ana, 1–30 noiembrie: sesiunea din 28.10 și cea din 1.12 nu intră
r = fisa.calculeaza(dj, "ana", date(2026, 11, 1), date(2026, 11, 30))
egal("nume", r["nume"], "Ana")
egal("zile cu lucru", r["zile_lucru"], 5)                 # 2, 3, 5, 6 și 10 noiembrie
egal("minute", r["minute"], 15 + 20 + 5 + 10 + 25 + 4 + 30)
egal("corecte (cu evaluarea)", r["corecte"], 6 + 9 + 8 + 0 + 7 + 10 + 12)
m = {x["materie"]: x for x in r["materii"]}
# Matematică fără evaluarea de început: 9/10 (3.11) + 0/0 (5.11, test) + 12/15 (10.11) = 21/25 = 84%
egal("matematică", (m["Matematică"]["corecte"], m["Matematică"]["total"], m["Matematică"]["procent"]), (21, 25, 84))
egal("matematică, zile", m["Matematică"]["zile"], 3)
egal("română", (m["Română"]["corecte"], m["Română"]["total"], m["Română"]["procent"]), (17, 18, 94))
egal("amestecate", (m["Exerciții amestecate"]["corecte"], m["Exerciții amestecate"]["total"]), (8, 10))
egal("ordinea materiilor", [x["materie"] for x in r["materii"]], ["Matematică", "Română", "Exerciții amestecate"])
egal("terminate", [(t["titlu"], t["nota"]) for t in r["terminate"]],
     [("Adunarea cu trecere peste ordin", 9.5), ("Citesc o poveste scurtă", None)])
egal("evaluări", r["evaluari"], ["Matematică"])
egal("activ", r["activ"], [{"titlu": "Scăderea cu împrumut", "zi": 1, "zile": 3}])
egal("urmează (după ordine)", r["urmeaza"], ["Engleză: culorile", "Înmulțirea"])
egal("lucru bun", r["lucru_bun"], "Ai luat 9,5 la testul „Adunarea cu trecere peste ordin”.")
egal("text mare", r["text_mare"], False)

# Dan: text mare, fără test corectat → propoziția vine din procente sau din zile
r2 = fisa.calculeaza(dj, "dan", date(2026, 11, 1), date(2026, 11, 30))
egal("Dan text mare", r2["text_mare"], True)
egal("Dan lucru bun", r2["lucru_bun"], "Ai lucrat 1 zi. Fiecare zi contează.")
egal("cursanți activi", fisa.cursanti_activi(dj, date(2026, 11, 1), date(2026, 11, 30)), ["ana", "dan"])

# Comparația cu perioada anterioară
egal("luna trecută", fisa.perioada_anterioara(date(2026, 11, 1), date(2026, 11, 30)), (date(2026, 10, 1), date(2026, 10, 31)))
egal("perioadă de 11 zile", fisa.perioada_anterioara(date(2026, 11, 24), date(2026, 12, 4)), (date(2026, 11, 13), date(2026, 11, 23)))
egal("comparație +34", fisa.comparatie(84, 50), "mai bine")
egal("comparație +2", fisa.comparatie(80, 78), "la fel")
egal("comparație -10", fisa.comparatie(70, 80), "mai puțin")
egal("matematică față de octombrie", (m["Matematică"].get("inainte"), m["Matematică"].get("comparatie")), (50, "mai bine"))
egal("română fără date în octombrie", "comparatie" in m["Română"], False)
egal("are comparație", r["are_comparatie"], True)
if "Față de data trecută" not in fisa.html_fisa(r):
    ERORI.append("tabelul nu are coloana de comparație")
fara = fisa.calculeaza(dj, "ana", date(2026, 11, 1), date(2026, 11, 30), cu_comparatie=False)
if "Față de data trecută" in fisa.html_fisa(fara):
    ERORI.append("coloana de comparație apare fără date")

# Evaluările de început nu apar cu titlul lor („Diagnostic: …”) la „Acum lucrezi la” și „Urmează”
import copy
dj2 = copy.deepcopy(dj)
dj2["blocuri"].append(["ana", "7", "a-eval-rom", "1", "Diagnostic: de unde pornim", "Română", "1", "FALSE", "10", "900", "activ", "0", "", "1", "9"])
dj2["blocuri"].append(["ana", "0", "a-eval-eng", "1", "Diagnostic: engleză", "Engleză", "1", "FALSE", "10", "900", "nou", "0", "", "1", "10"])
r3 = fisa.calculeaza(dj2, "ana", date(2026, 11, 1), date(2026, 11, 30))
h3 = fisa.html_fisa(r3)
if "Diagnostic" in h3:
    ERORI.append("fișa afișează titlul unei evaluări de început („Diagnostic: …”)")
egal("evaluare activă, afișată neutru", r3["activ"][-1]["titlu"], "Evaluarea de început (română)")
egal("evaluare nouă, prima în „Urmează”", r3["urmeaza"][0], "Evaluarea de început (engleză)")

# Cazuri-limită: tab gol, date în format zz.ll.aaaa
dj3 = copy.deepcopy(dj)
dj3["teste"] = []
dj3["sesiuni"] = [dj3["sesiuni"][0]] + [[("10.11.2026" if i == 0 else x) for i, x in enumerate(rr)] for rr in dj3["sesiuni"][1:] if rr[0] == "2026-11-10"]
r4 = fisa.calculeaza(dj3, "ana", date(2026, 11, 1), date(2026, 11, 30))
egal("date zz.ll.aaaa", r4["zile_lucru"], 1)
egal("fără teste", r4["teste"], [])

# Text mare: baza de 16 pt
if ".mare { --base: 16pt; }" not in fisa.CSS:
    ERORI.append("textul mare nu mai e 16 pt")

# HTML: fără diagnostice și fără păreri
h = fisa.html_fisa(r).lower()
for cuvant in ["prea ușor", "prea greu", "grabă", "diagnostic", "intelect", "„greu”", "„usor”"]:
    if cuvant in h:
        ERORI.append(f"fișa conține „{cuvant}”")
if "class='mare'" not in fisa.html_fisa(r2):
    ERORI.append("fișa lui Dan nu are textul mare")

# PDF: exact o pagină A4 (doar cu --pdf, cere Chromium)
if "--pdf" in sys.argv:
    with tempfile.TemporaryDirectory() as d:
        for rr in (r, r2):
            _, pdf = fisa.scrie(rr, d)
            info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
            if "Pages:           1" not in info or "(A4)" not in info:
                ERORI.append(f"PDF-ul pentru {rr['nume']} nu e o pagină A4: {info}")

if ERORI:
    print("\n".join("EȘUAT: " + e for e in ERORI))
    sys.exit(1)
print("OK: toate testele fișei trec" + (" (cu PDF)" if "--pdf" in sys.argv else ""))
