# Pas cu Pas – fișe de progres

O fișă de o pagină A4 pentru fiecare cursant, făcută din Sheet-ul „Pas cu Pas – date”. Fișa arată:
- o propoziție încurajatoare, din date (de exemplu, cea mai bună notă la test);
- zilele cu lucru, exercițiile corecte și minutele de lucru;
- pe materii: zilele, corecte din total, procentul și, dacă există date, comparația cu perioada trecută („mai bine”, „la fel”, „mai puțin”, la un prag de 5 puncte);
- ce a terminat (cu nota la test), la ce lucrează acum și următoarele 3 lecții.

Pentru cursanții din lista `text_mare`, fișa are text de 16 pt, propoziții în loc de tabel și doar comparațiile pozitive.

Fișa **nu** conține diagnostice (prea ușor / prea greu / grabă), părerile cursantului sau alte date personale. Evaluările de început apar doar ca „gata” și nu intră în procente.

## Cum le faci în fiecare lună

Cere-i lui Claude, într-un chat cu acces la Google Sheets și Google Drive:

> Fă fișele Pas cu Pas pentru luna decembrie 2026 (după README-ul din no-waste-lab/projects/pas-cu-pas-fise).

Claude urmează pașii de mai jos.

1. **Citește din Sheet, doar citire.** ID-ul Sheet-ului e în skill-ul `pas-cu-pas-plan-adaptiv` („Ce știi dinainte”). Intervalele:
   - `Analiza!A1:Q400` → „sesiuni”;
   - `Analiza!X1:AL300` → „blocuri”;
   - `Teste!A1:I200` → „teste”, fără coloana `poze`.
   Le pune într-un JSON (`date_reale.json`), cu aceeași structură ca `date_test.json`, plus două câmpuri:
   - `nume`: prenumele pentru fiecare cod de cursant (`sora`, `frate`, `ilie`, `cristi`), din lista „Cursanți” a aceluiași skill. Fără ele, pe fișă apare codul (de exemplu „Sora”), iar `fisa.py` dă un avertisment;
   - `text_mare`: codurile cursanților pentru care skill-ul cere „text mare”.
   Fișierul stă în directorul temporar al sesiunii (de exemplu `$TMP/pcp/`), **nu** în repo: sunt date despre minori.
2. **Face fișele** în același director temporar:
   ```
   python3 fisa.py $TMP/pcp/date_reale.json --toti --de 2026-12-01 --pana 2026-12-31 --out $TMP/pcp/fise
   ```
   `--toti` face fișe pentru toți cursanții cu cel puțin o sesiune în perioadă. Pentru unul singur: `--copil sora`. Pentru o lună întreagă, comparația se face cu luna calendaristică trecută; pentru altă perioadă, cu perioada de aceeași lungime de dinainte. Playwright și Chromium sunt deja în mediul cloud.
3. **Verifică.** Fiecare PDF are o pagină (`pdfinfo`). La fiecare fișă, compară 3 cifre cu rândurile din `Analiza!A:Q`. Atenție: procentele de pe fișă includ și exercițiile extra, deci diferă de `Analiza!AN:AY`, unde sunt doar lecțiile.
4. **Urcă PDF-urile** în folderul agentului Pas cu Pas din Drive, `1VrZuHLrWCR_ShsC-3m5R1hwpM8uMApzF` (`create_file`, `contentMimeType: application/pdf`, `disableConversionToGoogleType: true`). Nu pune în repo sau în panou fișele, cifrele sau linkurile lor.

## Teste

```
python3 -B test_fisa.py          # calculele, pe date fictive
python3 -B test_fisa.py --pdf    # plus PDF-ul de o pagină A4 (cere Chromium/Playwright)
```

## Fișiere

- `fisa.py` – calculul (`calculeaza`), pagina HTML și PDF-ul;
- `date_test.json` – date **fictive** pentru teste;
- `test_fisa.py` – testele.
