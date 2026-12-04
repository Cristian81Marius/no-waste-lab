# HANDOFF – buget din extras

Făcut: etapa 1 (în review).
- `index.html` e publicat ca artefact: https://claude.ai/artifact/8dUV9QoJpv6SwadAprqv2V (privat).
- Pagina se deschide cu un exemplu fictiv, marcat „Exemplu”. Pentru un CSV încărcat, recunoaște antetul (sau îți cere coloanele), apoi arată barele pe categorii, cifrele lunii, comercianții principali și lista de tranzacții.
- `python3 gen_date_test.py && node test.cjs --capturi` trece pe 4 formate fictive (Revolut, bancă RO cu debit/credit și Windows-1250, cu ghilimele, antet necunoscut) × 2 luni. Testul verifică și că nu există cereri în rețea și că la 375 px nu apare scroll orizontal.

Următorul pas: etapa 2.
- Secțiunea „Se repetă lunar”: același comerciant, sumă apropiată, în cel puțin 2 luni diferite.
- Comparația pe categorii cu luna anterioară.
- Datele de test au deja 3 abonamente plantate (`asteptat.json` → `abonamente`).

Context:
- Republicarea: același `file_path` (`projects/buget-extras/index.html`) cu unealta Artifact păstrează URL-ul.
- Totalurile pentru teste sunt în `#totaluri[data-json]`; luna curentă în `#rezultat[data-luna]`.

Capcane:
- Sumele românești „1.234,56”; separatorul se detectează după frecvență în primele 20 de rânduri.
- Ordinea regulilor contează: „TAZZ BY EMAG” trebuie să fie la restaurante, iar „STB ABONAMENT” la transport. De aceea nu folosim cuvântul-cheie „abonament”.
- Fișierele Windows-1250 se citesc cu TextDecoder, după ce încercarea UTF-8 (fatal) eșuează.
