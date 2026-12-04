# Review – fișe de progres Pas cu Pas

## 5 decembrie 2026, runda 1 (revizor separat)

- Etapa 1: **ok**.
  - Testele trec, iar PDF-ul are o pagină A4.
  - Cifrele fișei reale, recalculate independent din Sheet, se potrivesc.
  - Fișa nu are diagnostice, păreri sau date de sănătate.
- Etapa 2: **probleme**. Blocurile de evaluare de început, active sau noi, ar fi apărut cu titlul lor (de exemplu „Diagnostic: …”).
- Etapa 3: **probleme**.
  - README-ul nu spunea de unde iei prenumele și setarea de text mare și nici unde e folderul din Drive.
  - Pagina proiectului din panou era în urmă (fusese actualizată în paralel cu review-ul).

Reparat de constructor:
- evaluările de început apar ca „Evaluarea de început (materie)”, cu test;
- README complet: sursa prenumelor și a textului mare (skill-ul `pas-cu-pas-plan-adaptiv`, fără să le copiem în repo), folderul din Drive, nota despre procente, `--out` în directorul temporar;
- cazuri-limită: tab gol, date zz.ll.aaaa, mesaj la `--toti` fără cursanți, avertisment la un prenume lipsă.

## 5 decembrie 2026, runda 2

Verdict: **ok** la toate cele 3 etape. Fișele reale, regenerate cu codul nou, sunt identice cu cele din Drive. În repo nu au intrat date reale.

Mărunțișuri rămase, fără să blocheze:
- mesajul pentru `--toti` și avertismentul pentru un prenume lipsă sunt verificate manual, nu au test;
- `_data` nu acceptă date fără zero în față (`1.12.2026`); Sheet-ul folosește ISO;
- o evaluare fără materie ar apărea ca „Evaluarea de început ()”.
