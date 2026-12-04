# Plan – fișe de progres Pas cu Pas

## [x] Etapa 1 – Fișa unui cursant, din datele reale
**Livrabil:** `fisa.py` (citește un JSON cu datele exportate din Sheet și scrie HTML + PDF), `date_test.json` (fictiv) și prima fișă reală (Sefora, luna noiembrie 2026) în folderul agentului din Drive.
*Modificat la execuție (4.12.2026):* programul a început pe 24 noiembrie, deci prima fișă acoperă 24 noiembrie – 4 decembrie 2026.
**Criterii de acceptare:**
- `python3 fisa.py date_test.json --copil ana --de 2026-11-01 --pana 2026-11-30` produce un PDF de exact o pagină A4 (verificat cu `pdfinfo`; testul: `python3 -B test_fisa.py --pdf`);
- pe fișa reală, 3 cifre (sesiuni, procent corecte la o materie, o notă la test) se potrivesc cu Sheet-ul;
- fișa nu conține diagnostice și nici date despre sănătate.

## [x] Etapa 2 – Toți cursanții activi și varianta cu text mare
**Livrabil:** fișe pentru toți cursanții activi în luna aleasă; varianta cu text mare și propoziții scurte pentru Emanuel; comparația cu luna trecută pe materie.
**Criterii de acceptare:**
- câte un PDF de o pagină pentru fiecare cursant activ (după `Analiza!CE:CG`);
- la Emanuel, textul de bază are cel puțin 16 pt;
- comparația „mai bine / la fel / mai greu” e calculată în cod și testată pe datele fictive.
*Modificat la execuție:*
- eticheta „mai greu” a devenit „mai puțin”, ca să nu sune a diagnostic;
- cursanții activi sunt cei cu cel puțin o sesiune în perioada aleasă (pe 4.12 dă aceiași doi cursanți ca `Analiza!CE:CG`).

## [x] Etapa 3 – Predarea
**Livrabil:** `README.md` cu ce face, de unde ia datele și ce îi ceri lui Claude în fiecare lună („Fă fișele Pas cu Pas pentru luna X”); fișele lunii curente în Drive, cu linkurile în pagina proiectului.
**Criterii de acceptare:**
- o sesiune nouă poate reface fișele doar din README;
- linkurile Drive se deschid.
*Modificat la execuție:* în pagina proiectului e linkul folderului din Drive, nu al fiecărei fișe, ca datele despre minori să nu ajungă în panou.
