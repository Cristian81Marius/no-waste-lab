#!/usr/bin/env python3
"""Generează extrase de cont FICTIVE în mai multe formate și totalurile așteptate pe categorii.

Rulează: python3 gen_date_test.py   → date_test/*.csv și date_test/asteptat.json
Categoria fiecărei tranzacții e știută de generator („adevărul”), deci testul verifică independent
regulile de categorisire ale paginii.
"""
import json
import os
import random

AICI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(AICI, "date_test")

# (descriere de pe extras, categoria corectă, sumă minimă, sumă maximă)
COMERCIANTI = [
    ("KAUFLAND BUCURESTI 1234", "Alimente", 60, 320),
    ("LIDL DISCOUNT SRL 0087", "Alimente", 40, 260),
    ("MEGA IMAGE 0412 BUCURESTI", "Alimente", 15, 140),
    ("PROFI ROM FOOD 1983", "Alimente", 10, 90),
    ("Glovo*Order 88172", "Restaurante și livrări", 35, 120),
    ("TAZZ BY EMAG", "Restaurante și livrări", 40, 150),
    ("MCDONALDS UNIRII", "Restaurante și livrări", 25, 70),
    ("OMV 4021 PIPERA", "Transport", 150, 320),
    ("PETROM 2210 MILITARI", "Transport", 120, 300),
    ("BOLT.EU/O/2611", "Transport", 15, 60),
    ("STB ABONAMENT CARD", "Transport", 80, 80),
    ("ENEL ENERGIE MUNTENIA", "Utilități", 120, 260),
    ("ENGIE ROMANIA GAZ", "Utilități", 90, 400),
    ("DIGI ROMANIA FACTURA", "Utilități", 60, 60),
    ("FARMACIA CATENA 455", "Sănătate", 20, 140),
    ("SENSIBLU 0123", "Sănătate", 15, 90),
    ("EMAG.RO MARKETPLACE", "Cumpărături", 50, 600),
    ("DEDEMAN BUCURESTI", "Cumpărături", 40, 350),
    ("IKEA PIPERA", "Cumpărături", 60, 500),
    ("ATM BCR RETRAGERE NUMERAR", "Numerar", 100, 400),
    ("PAPETARIA ION SRL", "Altele", 10, 60),
]
ABONAMENTE = [  # aceeași sumă, lunar, aceeași zi
    ("NETFLIX.COM AMSTERDAM", "Abonamente", 59.99, 7),
    ("SPOTIFY P2A3B4C5", "Abonamente", 25.99, 12),
    ("GOOGLE *YouTubePremium", "Abonamente", 32.99, 18),
]
VENITURI = [("SALARIU NOIEMBRIE ACME SRL", "Venituri", 7200, 1), ("TRANSFER DE LA POPESCU ANA", "Venituri", 300, 20)]
TRANSFER_PROPRIU = ("TRANSFER CATRE CONT ECONOMII", "Transferuri", 1000, 15)

LUNI = [(2026, 10), (2026, 11)]


def tranzactii(seed):
    rnd = random.Random(seed)
    out = []
    for an, luna in LUNI:
        for _ in range(28):
            desc, cat, a, b = rnd.choice(COMERCIANTI)
            out.append({"zi": (an, luna, rnd.randint(1, 28)), "desc": desc, "cat": cat,
                        "suma": -round(rnd.uniform(a, b), 2)})
        for desc, cat, s, zi in ABONAMENTE:
            out.append({"zi": (an, luna, zi), "desc": desc, "cat": cat, "suma": -s})
        for desc, cat, s, zi in VENITURI:
            out.append({"zi": (an, luna, zi), "desc": desc.replace("NOIEMBRIE", "OCTOMBRIE" if luna == 10 else "NOIEMBRIE"),
                        "cat": cat, "suma": float(s)})
        d, c, s, zi = TRANSFER_PROPRIU
        out.append({"zi": (an, luna, zi), "desc": d, "cat": c, "suma": -float(s)})
        out.append({"zi": (an, luna, 27), "desc": "PAPETARIA ION SRL", "cat": "Altele", "suma": -round(rnd.uniform(10, 40), 2)})
    out.sort(key=lambda t: t["zi"])
    return out


def asteptat(tr):
    rez = {}
    for t in tr:
        luna = f"{t['zi'][0]}-{t['zi'][1]:02d}"
        rez.setdefault(luna, {}).setdefault(t["cat"], 0.0)
        rez[luna][t["cat"]] = round(rez[luna][t["cat"]] + t["suma"], 2)
    return rez


def ro(x):
    """1234.5 → „1.234,50”"""
    s = f"{abs(x):,.2f}".replace(",", " ").replace(".", ",").replace(" ", ".")
    return s


def main():
    os.makedirs(OUT, exist_ok=True)
    rezultat = {}

    # 1. Revolut: virgulă, punct zecimal, sumă cu semn, dată ISO cu oră; alimentări, schimb valutar și economii
    #    (sunt transferuri: nu venituri, nu cheltuieli)
    tr = tranzactii(1)
    for an, luna in LUNI:
        tr += [{"zi": (an, luna, 2), "desc": "Top-Up by *1234", "cat": "Transferuri", "suma": 1500.0, "tip": "TOPUP"},
               {"zi": (an, luna, 9), "desc": "Exchanged to EUR", "cat": "Transferuri", "suma": -300.0, "tip": "EXCHANGE"},
               {"zi": (an, luna, 25), "desc": "To RON Savings", "cat": "Transferuri", "suma": -200.0, "tip": "TRANSFER"}]
    tr.sort(key=lambda t: t["zi"])
    with open(os.path.join(OUT, "revolut.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("Type,Product,Started Date,Completed Date,Description,Amount,Fee,Currency,State,Balance\r\n")
        for t in tr:
            y, m, d = t["zi"]
            f.write(f"{t.get('tip', 'CARD_PAYMENT')},Current,{y}-{m:02d}-{d:02d} 10:15:00,{y}-{m:02d}-{d:02d} 18:40:12,"
                    f"{t['desc']},{t['suma']:.2f},0.00,RON,COMPLETED,1000.00\r\n")
        f.write("CARD_PAYMENT,Current,2026-11-21 10:00:00,2026-11-21 10:00:00,AMAZON DE,-49.90,0.00,EUR,COMPLETED,10.00\r\n")
    rezultat["revolut.csv"] = asteptat(tr)   # rândul în EUR nu intră în totaluri

    # 2. Bancă românească: rânduri înainte de antet, „;”, debit/credit separate, „1.234,56”, Windows-1250
    tr = tranzactii(2)
    linii = ["Extras de cont;;;;", "Titular: Exemplu Fictiv;;;;", "Perioada: 01.10.2026 - 30.11.2026;;;;", ";;;;",
             "Data tranzactie;Descriere;Debit;Credit;Sold"]
    for t in tr:
        y, m, d = t["zi"]
        desc = "Plată la comerciant " + t["desc"] if t["suma"] < 0 else "Încasare " + t["desc"]
        deb, cre = (ro(t["suma"]), "") if t["suma"] < 0 else ("", ro(t["suma"]))
        linii.append(f"{d:02d}.{m:02d}.{y};{desc};{deb};{cre};5.000,00")
    with open(os.path.join(OUT, "banca_ro.csv"), "w", encoding="cp1250", newline="") as f:
        f.write("\r\n".join(linii) + "\r\n")
    rezultat["banca_ro.csv"] = asteptat(tr)

    # 3. Ghilimele peste tot, sumă cu semn în format românesc, dată cu „/”
    tr = tranzactii(3)
    with open(os.path.join(OUT, "ghilimele.csv"), "w", encoding="utf-8", newline="") as f:
        f.write('"Data","Detalii tranzactie","Suma (RON)"\r\n')
        for t in tr:
            y, m, d = t["zi"]
            semn = "-" if t["suma"] < 0 else ""
            f.write(f'"{d:02d}/{m:02d}/{y}","{t["desc"]}, ref. {y}{m:02d}{d:02d}","{semn}{ro(t["suma"])}"\r\n')
    rezultat["ghilimele.csv"] = asteptat(tr)

    # 3b. BT: virgulă, descrieri între ghilimele cu virgule, prefixe „Plata la POS non-BT cu card VISA 4111”,
    #     date în descriere, coloana „Data valuta”, rânduri de total la final (de sărit)
    tr = tranzactii(5)
    with open(os.path.join(OUT, "bt_pos.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("Data tranzactie,Data valuta,Descriere,Referinta tranzactiei,Debit,Credit,Sold contabil\r\n")
        for i, t in enumerate(tr):
            y, m, d = t["zi"]
            if t["suma"] < 0:
                pref = f"Cumparare POS {d:02d}/{m:02d}/{y} " if i % 3 == 0 else "Plata la POS non-BT cu card VISA 4111 "
                desc = f'"{pref}{t["desc"]}, BUCURESTI, RO"'
                deb, cre = f'"{-t["suma"]:,.2f}"', ""
            else:
                desc, deb, cre = f'"Incasare {t["desc"]}"', "", f'"{t["suma"]:,.2f}"'
            f.write(f"{d:02d}.{m:02d}.{y},{d:02d}.{m:02d}.{y},{desc},REF{i:05d},{deb},{cre},\r\n")
        f.write('Rulaj total,,,,,,\r\n')
    rezultat["bt_pos.csv"] = asteptat(tr)

    # 3c. BT cu „;” în descriere (după exemplele publice de extrase BT): „…card VISA;EPOS 02/10/2026 74160000
    #     TID:74160000 NETFLIX.COM AMSTERDAM RO 59,99 RON valoare tranzactie: … RRN:…;REF: …”, debit cu minus
    tr = tranzactii(6)
    with open(os.path.join(OUT, "bt_epos.csv"), "w", encoding="utf-8", newline="") as f:
        f.write('"Data tranzactie","Data valuta","Descriere","Referinta tranzactiei","Debit","Credit","Sold contabil"\r\n')
        for i, t in enumerate(tr):
            y, m, d = t["zi"]
            if t["suma"] < 0:
                v = ro(t["suma"])
                desc = (f"Plata la POS non-BT cu card VISA;EPOS {d:02d}/{m:02d}/{y} {74160000 + i} TID:{74160000 + i} "
                        f"{t['desc']} RO {v} RON valoare tranzactie: {v} RON RRN:{926400000000 + i} comision tranzactie 0,00 RON;REF: {1200000 + i}")
                deb, cre = "-" + v, ""
            else:
                desc, deb, cre = f"Incasare OP - canal electronic;{t['desc']};REF: {1300000 + i}", "", ro(t["suma"])
            f.write(f'"{d:02d}.{m:02d}.{y}","{d:02d}.{m:02d}.{y}","{desc}","REF{i}","{deb}","{cre}",""\r\n')
    rezultat["bt_epos.csv"] = asteptat(tr)

    # 3d. Antet „Suma debit” / „Suma credit” (fără semn), „;”
    tr = tranzactii(7)
    with open(os.path.join(OUT, "suma_debit.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("Data;Descriere;Suma debit;Suma credit;Sold\r\n")
        for t in tr:
            y, m, d = t["zi"]
            deb, cre = (ro(t["suma"]), "") if t["suma"] < 0 else ("", ro(t["suma"]))
            f.write(f"{d:02d}.{m:02d}.{y};{t['desc']};{deb};{cre};4.754,70\r\n")
    rezultat["suma_debit.csv"] = asteptat(tr)

    # 3e. O tranzacție pe mai multe rânduri (stil ING, fictiv, după descrieri publice): data în litere,
    #     rândurile următoare au doar descrierea („Terminal: …”)
    tr = tranzactii(8)
    LUNA_RO = {10: "octombrie", 11: "noiembrie"}
    with open(os.path.join(OUT, "multi_rand.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("Data,,,Detalii tranzactie,,Debit,Credit\r\n")
        for t in tr:
            y, m, d = t["zi"]
            if t["suma"] < 0:
                rand = ["Cumparare POS", "Nr. card: ****1234", f"Terminal: {t['desc']}", f"Data: {d:02d}-{m:02d}-{y} Autorizare: 123456"]
                deb, cre = f'"{ro(t["suma"])}"', ""
            else:
                rand = ["Incasare", f"Ordonator: {t['desc']}"]
                deb, cre = "", f'"{ro(t["suma"])}"'
            f.write(f"{d:02d} {LUNA_RO[m]} {y},,,{rand[0]},,{deb},{cre}\r\n")
            for r in rand[1:]:
                f.write(f",,,{r},,,\r\n")
    rezultat["multi_rand.csv"] = asteptat(tr)

    # 4. Antet necunoscut: coloanele se aleg manual (data = C2, descriere = C3, sumă = C4)
    tr = tranzactii(4)
    with open(os.path.join(OUT, "necunoscut.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("C1;C2;C3;C4\r\n")
        for i, t in enumerate(tr):
            y, m, d = t["zi"]
            f.write(f"{i + 1};{y}-{m:02d}-{d:02d};{t['desc']};{t['suma']:.2f}\r\n")
    rezultat["necunoscut.csv"] = asteptat(tr)

    with open(os.path.join(OUT, "asteptat.json"), "w", encoding="utf-8") as f:
        json.dump({
            "abonamente": [a[0] for a in ABONAMENTE],
            # comercianți cu sumă fixă (abonament STB, factura Digi): pot apărea corect ca „se repetă lunar”
            "permise_ca_repetate": [c[0] for c in COMERCIANTI if c[2] == c[3]],
            "fisiere": rezultat}, f, ensure_ascii=False, indent=1)
    print("Am scris", ", ".join(sorted(rezultat)), "și asteptat.json")


if __name__ == "__main__":
    main()
