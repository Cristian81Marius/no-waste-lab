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

1. **Citește din Sheet, doar citire.** ID-ul Sheet-ului e în skill-ul `pas-cu-pas-plan-adaptiv`. Intervalele:
   - `Analiza!A1:Q400` → „sesiuni”;
   - `Analiza!X1:AL300` → „blocuri”;
   - `Teste!A1:I200` → „teste”, fără coloana `poze`.
   Le pune într-un JSON, cu aceeași structură ca `date_test.json`, plus `nume` (prenumele cursanților) și `text_mare`. Fișierul stă în directorul temporar al sesiunii, **nu** în repo.
2. **Face fișele:**
   ```
   pip install --break-system-packages playwright   # dacă lipsește; în mediul cloud e deja instalat
   python3 fisa.py DATE.json --toti --de 2026-12-01 --pana 2026-12-31 --out fise
   ```
   `--toti` face fișe pentru toți cursanții cu cel puțin o sesiune în perioadă. Pentru unul singur: `--copil sora`. Pentru o lună întreagă, comparația se face cu luna trecută; pentru altă perioadă, cu perioada de aceeași lungime de dinainte.
3. **Verifică.** Fiecare PDF are o pagină (`pdfinfo`). La fiecare fișă, compară 3 cifre cu Sheet-ul.
4. **Urcă PDF-urile** în folderul agentului Pas cu Pas din Drive (`create_file`, cu `disableConversionToGoogleType: true`). Nu le pune în repo sau în panou.

## Teste

```
python3 -B test_fisa.py          # calculele, pe date fictive
python3 -B test_fisa.py --pdf    # plus PDF-ul de o pagină A4 (cere Chromium/Playwright)
```

## Fișiere

- `fisa.py` – calculul (`calculeaza`), pagina HTML și PDF-ul;
- `date_test.json` – date **fictive** pentru teste;
- `test_fisa.py` – testele.
