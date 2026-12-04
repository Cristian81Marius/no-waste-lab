#!/usr/bin/env python3
"""Pas cu Pas – fișa de progres a unui cursant (HTML + PDF A4, o pagină).

Folosire:
    python3 fisa.py DATE.json --copil sora --de 2026-11-24 --pana 2026-12-04 [--out DIR] [--fara-pdf]
    python3 fisa.py DATE.json --toti --de ... --pana ...      # toți cursanții activi în perioadă

DATE.json are valorile citite din Sheet-ul „Pas cu Pas – date” (doar citire), ca liste de rânduri cu antet:
    "sesiuni": Analiza!A1:Q   "blocuri": Analiza!X1:AL   "teste": Teste!A1:I (fără coloana poze)
    "nume": {"sora": "Sefora", ...}   "text_mare": ["frate"]
Datele reale NU intră în repo: exportul stă în directorul temporar al sesiunii, iar PDF-urile merg în Drive.

Fișa e încurajatoare și concretă: ce a făcut, cum i-a mers pe materii, notele la teste, ce urmează.
Nu conține diagnostice (prea ușor / prea greu / grabă), păreri sau date despre sănătate.
"""
import argparse
import html
import json
import os
import sys
from collections import defaultdict
from datetime import date, timedelta

LUNI = ["", "ianuarie", "februarie", "martie", "aprilie", "mai", "iunie", "iulie", "august",
        "septembrie", "octombrie", "noiembrie", "decembrie"]


# ---------------------------------------------------------------- date

def _randuri(tabel):
    if not tabel:
        return []                      # tab gol, fără antet
    antet, *rest = tabel
    return [dict(zip(antet, r + [""] * (len(antet) - len(r)))) for r in rest if any(r)]


def _int(x):
    try:
        return int(str(x).replace(",", ".").split(".")[0])
    except ValueError:
        return 0


def _num(x):
    try:
        return float(str(x).replace(",", "."))
    except ValueError:
        return None


def _data(s):
    s = str(s).strip()
    if len(s) >= 10 and s[2] == "." and s[5] == ".":      # zz.ll.aaaa
        return date(int(s[6:10]), int(s[3:5]), int(s[0:2]))
    return date.fromisoformat(s[:10])


def perioada_anterioara(de, pana):
    """Luna calendaristică trecută, dacă [de, pana] e o lună întreagă; altfel perioada de aceeași lungime de dinainte."""
    urm = pana + timedelta(days=1)
    if de.day == 1 and urm.day == 1:
        sf = de - timedelta(days=1)
        return sf.replace(day=1), sf
    n = (pana - de).days + 1
    return de - timedelta(days=n), de - timedelta(days=1)


def comparatie(proc_acum, proc_inainte):
    """„mai bine” / „la fel” / „mai puțin”, după diferența în puncte procentuale (prag 5)."""
    d = proc_acum - proc_inainte
    if d >= 5:
        return "mai bine"
    if d <= -5:
        return "mai puțin"
    return "la fel"


def calculeaza(date_json, copil, de, pana, cu_comparatie=True):
    """Toate cifrele fișei, într-un dicționar (testabil fără HTML)."""
    ses = [r for r in _randuri(date_json["sesiuni"]) if r["copil"] == copil and de <= _data(r["data"]) <= pana]
    blocuri = [r for r in _randuri(date_json["blocuri"]) if r["copil"] == copil]
    teste = [r for r in _randuri(date_json["teste"]) if r["copil"] == copil and de <= _data(r["data"]) <= pana]
    titlu_bloc = {b["bloc_id"]: b["titlu"] for b in blocuri}

    eval_initiala = lambda bid: "-eval" in bid
    lectii = [r for r in ses if r["tip"] not in ("extra", "joc")]

    pe_materie = defaultdict(lambda: {"corecte": 0, "total": 0, "zile": set()})
    for r in ses:
        if eval_initiala(r["bloc_id"]):
            continue
        m = r["materie"] or "Amestecat"
        t = _int(r["total"])
        if t:
            pe_materie[m]["corecte"] += _int(r["corecte"])
            pe_materie[m]["total"] += t
        pe_materie[m]["zile"].add(r["data"])
    materii = []
    for m, v in pe_materie.items():
        if not v["total"]:
            continue
        materii.append({
            "materie": "Exerciții amestecate" if m == "Amestecat" else m,
            "zile": len(v["zile"]), "corecte": v["corecte"], "total": v["total"],
            "procent": round(100 * v["corecte"] / v["total"]),
        })
    ordine = {"Matematică": 0, "Română": 1, "Engleză": 2}
    materii.sort(key=lambda x: (ordine.get(x["materie"], 5), x["materie"]))

    note = {t["bloc_id"]: _num(t["nota"]) for t in teste if t["stare"] == "corectat" and _num(t["nota"]) is not None}
    in_perioada = {r["bloc_id"] for r in lectii if r["bloc_id"]}
    terminate = [
        {"titlu": b["titlu"], "materie": b["materie"], "nota": note.get(b["bloc_id"])}
        for b in sorted(blocuri, key=lambda b: _int(b["ordine"]))
        if b["stare"] in ("trecut", "test_trimis") and b["bloc_id"] in in_perioada and not eval_initiala(b["bloc_id"])
    ]
    evaluari = [b["materie"] for b in blocuri if eval_initiala(b["bloc_id"]) and b["bloc_id"] in in_perioada]
    def titlu_afisat(b):
        # Evaluările de început au uneori titluri ca „Diagnostic: …”; pe fișă apar neutru.
        return f"Evaluarea de început ({b['materie'].lower()})" if eval_initiala(b["bloc_id"]) else b["titlu"]

    in_ordine = sorted(blocuri, key=lambda b: _int(b["ordine"]))
    activ = [{"titlu": titlu_afisat(b), "zi": _int(b["zi_progres"]), "zile": _int(b["zile"])}
             for b in in_ordine if b["stare"] == "activ"]
    urmeaza = [titlu_afisat(b) for b in in_ordine if b["stare"] == "nou"][:3]

    rezultat = {
        "copil": copil,
        "nume": date_json.get("nume", {}).get(copil, copil.capitalize()),
        "de": de, "pana": pana,
        "zile_lectii": len({r["data"] for r in lectii}),
        "zile_lucru": len({r["data"] for r in ses}),
        "corecte": sum(_int(r["corecte"]) for r in ses),
        "minute": sum(_int(r["minute"]) for r in ses),
        "materii": materii, "terminate": terminate, "evaluari": evaluari,
        "teste": [{"titlu": titlu_bloc.get(bid, bid), "nota": n} for bid, n in note.items()],
        "activ": activ, "urmeaza": urmeaza,
        "text_mare": copil in date_json.get("text_mare", []),
    }
    rezultat["are_comparatie"] = False
    if cu_comparatie:
        a, b = perioada_anterioara(de, pana)
        inainte = {x["materie"]: x for x in calculeaza(date_json, copil, a, b, cu_comparatie=False)["materii"]}
        for x in materii:
            p = inainte.get(x["materie"])
            if p and p["total"] >= 10 and x["total"] >= 10:
                x["inainte"] = p["procent"]
                x["comparatie"] = comparatie(x["procent"], p["procent"])
                rezultat["are_comparatie"] = True
        rezultat["perioada_anterioara"] = (a, b)
    rezultat["lucru_bun"] = _lucru_bun(rezultat)
    return rezultat


def _lucru_bun(r):
    """O propoziție încurajatoare, din date (fără interpretări)."""
    bune = [t for t in r["teste"] if t["nota"] is not None and t["nota"] >= 9]
    if bune:
        t = max(bune, key=lambda t: t["nota"])
        return f"Ai luat {_nota(t['nota'])} la testul „{t['titlu']}”."
    m = [x for x in r["materii"] if x["procent"] >= 80 and x["total"] >= 10]
    if m:
        x = max(m, key=lambda x: x["procent"])
        return f"La {x['materie'].lower()} ai rezolvat corect {x['procent']}% din exerciții."
    if r["zile_lucru"]:
        return f"Ai lucrat {r['zile_lucru']} {'zi' if r['zile_lucru'] == 1 else 'zile'}. Fiecare zi contează."
    return ""


def cursanti_activi(date_json, de, pana):
    return sorted({r["copil"] for r in _randuri(date_json["sesiuni"]) if de <= _data(r["data"]) <= pana})


# ---------------------------------------------------------------- HTML

def _perioada(de, pana):
    if de.year == pana.year and de.month == pana.month:
        return f"{de.day}–{pana.day} {LUNI[pana.month]} {pana.year}"
    if de.year == pana.year:
        return f"{de.day} {LUNI[de.month]} – {pana.day} {LUNI[pana.month]} {pana.year}"
    return f"{de.day} {LUNI[de.month]} {de.year} – {pana.day} {LUNI[pana.month]} {pana.year}"


def _nota(n):
    return f"{n:g}".replace(".", ",")


CSS = """
@page { size: A4; margin: 14mm 15mm; }
:root { --ink:#1f2933; --muted:#5f6b76; --accent:#2f6f5e; --soft:#eef5f2; --line:#d9e2dd; --base:11pt; }
* { box-sizing: border-box; }
body { margin:0; font-family: "DejaVu Sans", "Noto Sans", Arial, sans-serif; color: var(--ink); font-size: var(--base); line-height: 1.4; background:#fff; }
.mare { --base: 16pt; }
header { display:flex; justify-content:space-between; align-items:flex-end; border-bottom: 2px solid var(--accent); padding-bottom: 6pt; margin-bottom: 10pt; }
.brand { color: var(--accent); font-weight: 700; letter-spacing: .02em; font-size: .9em; text-transform: uppercase; }
h1 { margin: 2pt 0 0; font-size: 1.9em; }
.perioada { color: var(--muted); font-size: .95em; text-align:right; }
.bun { background: var(--soft); border-left: 4px solid var(--accent); padding: 8pt 10pt; margin: 0 0 10pt; font-size: 1.1em; font-weight: 600; }
.cifre { display:flex; gap: 8pt; margin-bottom: 12pt; }
.cifra { flex:1; border:1px solid var(--line); border-radius:6pt; padding: 6pt 8pt; }
.cifra b { display:block; font-size: 1.7em; color: var(--accent); line-height:1.1; }
.cifra span { color: var(--muted); font-size: .85em; }
h2 { font-size: 1.05em; margin: 12pt 0 5pt; color: var(--accent); }
table { width:100%; border-collapse: collapse; }
th, td { text-align:left; padding: 3pt 4pt; border-bottom: 1px solid var(--line); }
th { color: var(--muted); font-weight: 600; font-size: .85em; }
td.n, th.n { text-align:right; white-space:nowrap; }
.bara { height: 6pt; background: var(--line); border-radius: 3pt; overflow:hidden; min-width: 60pt; }
.bara i { display:block; height:100%; background: var(--accent); }
ul { margin: 0; padding-left: 14pt; }
li { margin: 2pt 0; }
.nota { color: var(--accent); font-weight: 700; }
.muted { color: var(--muted); }
footer { margin-top: 14pt; color: var(--muted); font-size: .8em; border-top: 1px solid var(--line); padding-top: 5pt; }
"""


def html_fisa(r):
    e = html.escape
    mare = r["text_mare"]
    parti = [f"""<header><div><div class="brand">Pas cu Pas · fișa mea</div><h1>{e(r['nume'])}</h1></div>
<div class="perioada">{e(_perioada(r['de'], r['pana']))}</div></header>"""]
    if r["lucru_bun"]:
        parti.append(f'<div class="bun">{e(r["lucru_bun"])}</div>')
    parti.append(f"""<div class="cifre">
<div class="cifra"><b>{r['zile_lucru']}</b><span>{'zi' if r['zile_lucru'] == 1 else 'zile'} cu lucru</span></div>
<div class="cifra"><b>{r['corecte']}</b><span>exerciții corecte</span></div>
<div class="cifra"><b>{r['minute']}</b><span>minute de lucru</span></div></div>""")

    if r["materii"]:
        if mare:
            def fraza(m):
                s = f"<li><b>{e(m['materie'])}</b>: {m['corecte']} corecte din {m['total']}"
                if m.get("comparatie") == "mai bine":
                    s += ". Mai bine ca data trecută!"
                return s + "</li>"
            parti.append("<h2>Pe materii</h2><ul>" + "".join(fraza(m) for m in r["materii"]) + "</ul>")
        else:
            cmp = r["are_comparatie"]
            semn = {"mai bine": "↑ mai bine", "la fel": "= la fel", "mai puțin": "↓ mai puțin"}

            def rand(m):
                s = (f"<tr><td>{e(m['materie'])}</td><td class='n'>{m['zile']}</td><td class='n'>{m['corecte']} din {m['total']}</td>"
                     f"<td class='n'>{m['procent']}%</td><td><div class='bara'><i style='width:{m['procent']}%'></i></div></td>")
                if cmp:
                    s += (f"<td class='n muted'>{semn[m['comparatie']]} <span>({m['inainte']}%)</span></td>"
                          if "comparatie" in m else "<td class='n muted'>–</td>")
                return s + "</tr>"
            cap = "<th class='n'>Față de data trecută</th>" if cmp else ""
            parti.append("<h2>Pe materii</h2><table><tr><th>Materia</th><th class='n'>Zile</th><th class='n'>Corecte</th>"
                         f"<th class='n'>%</th><th></th>{cap}</tr>{''.join(rand(m) for m in r['materii'])}</table>")

    gata = []
    if r["evaluari"]:
        gata.append("<li>Evaluările de început (" + e(", ".join(m.lower() for m in r["evaluari"])) + "): gata</li>")
    for t in r["terminate"]:
        nota = f" · test: <span class='nota'>{_nota(t['nota'])}</span>" if t["nota"] is not None else ""
        gata.append(f"<li>{e(t['titlu'])}{nota}</li>")
    if gata:
        parti.append("<h2>Ce ai terminat</h2><ul>" + "".join(gata) + "</ul>")
    if r["activ"]:
        parti.append("<h2>Acum lucrezi la</h2><ul>" + "".join(
            f"<li>{e(a['titlu'])} <span class='muted'>· ziua {a['zi']} din {a['zile']}</span></li>" for a in r["activ"]) + "</ul>")
    if r["urmeaza"]:
        parti.append("<h2>Urmează</h2><ul>" + "".join(f"<li>{e(t)}</li>" for t in r["urmeaza"]) + "</ul>")
    parti.append("<footer>Fișă făcută din aplicația Pas cu Pas. Cifrele numără exercițiile din lecții și din "
                 "exercițiile extra; evaluările de început nu intră în procente.</footer>")
    return (f"<!doctype html><html lang='ro'><head><meta charset='utf-8'><title>Pas cu Pas – {e(r['nume'])}</title>"
            f"<style>{CSS}</style></head><body class='{'mare' if mare else ''}'>{''.join(parti)}</body></html>")


# ---------------------------------------------------------------- PDF

def scrie(r, out_dir, pdf=True):
    os.makedirs(out_dir, exist_ok=True)
    baza = f"Pas cu Pas - fisa {r['nume']} - {r['de'].isoformat()} - {r['pana'].isoformat()}"
    cale_html = os.path.join(out_dir, baza + ".html")
    with open(cale_html, "w", encoding="utf-8") as f:
        f.write(html_fisa(r))
    cale_pdf = None
    if pdf:
        from playwright.sync_api import sync_playwright
        cale_pdf = os.path.join(out_dir, baza + ".pdf")
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page()
            pg.goto("file://" + os.path.abspath(cale_html))
            pg.pdf(path=cale_pdf, format="A4", print_background=True, prefer_css_page_size=True)
            b.close()
    return cale_html, cale_pdf


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("date")
    ap.add_argument("--copil")
    ap.add_argument("--toti", action="store_true")
    ap.add_argument("--de", required=True)
    ap.add_argument("--pana", required=True)
    ap.add_argument("--out", default="fise")
    ap.add_argument("--fara-pdf", action="store_true")
    a = ap.parse_args()
    dj = json.load(open(a.date, encoding="utf-8"))
    de, pana = date.fromisoformat(a.de), date.fromisoformat(a.pana)
    if not a.toti and not a.copil:
        sys.exit("Alege --copil sau --toti.")
    copii = cursanti_activi(dj, de, pana) if a.toti else [a.copil]
    if not copii:
        sys.exit("Niciun cursant n-a lucrat în perioada aleasă; nu am ce fișe să fac.")
    for c in copii:
        if c not in dj.get("nume", {}):
            print(f"ATENȚIE: „{c}” nu are prenume în „nume”; pe fișă apare „{c.capitalize()}”.", file=sys.stderr)
        r = calculeaza(dj, c, de, pana)
        h, p = scrie(r, a.out, pdf=not a.fara_pdf)
        print(f"{r['nume']}: {p or h}")


if __name__ == "__main__":
    main()
