# HANDOFF – buget din extras

Făcut: etapele 1 și 2 (în review).
- `index.html` e publicat ca artefact: https://claude.ai/artifact/8dUV9QoJpv6SwadAprqv2V (privat).
- Pagina se deschide cu un exemplu fictiv, marcat „Exemplu”. Pentru un CSV încărcat, recunoaște antetul (sau îți cere coloanele), apoi arată barele pe categorii, cifrele lunii, comercianții principali și lista de tranzacții.
- `python3 gen_date_test.py && node test.cjs --capturi` trece pe 4 formate fictive (Revolut, bancă RO cu debit/credit și Windows-1250, cu ghilimele, antet necunoscut) × 2 luni. Testul verifică și că nu există cereri în rețea și că la 375 px nu apare scroll orizontal.

- Etapa 2:
  - „Se repetă lunar”: același comerciant în cel puțin 2 luni, cel mult 2 plăți pe lună, sumă în ±3%, ziua lunii în ±6;
  - comparația pe categorii cu luna anterioară (`#totaluri[data-comparatie]`) și în titlu;
  - exemplul de la deschidere are octombrie și noiembrie;
  - testul verifică abonamentele plantate și lista de comercianți permiși (`permise_ca_repetate`).

Următorul pas: etapa 3.
- Muți o tranzacție în altă categorie, iar pagina ține minte regula pentru comerciant (localStorage, în try/catch).
- Export CSV cu categoriile puse (descărcarea nu merge în artefact, deci folosește un link `data:` sau textul de copiat).

Context:
- Republicarea: același `file_path` (`projects/buget-extras/index.html`) cu unealta Artifact păstrează URL-ul.
- Totalurile pentru teste sunt în `#totaluri[data-json]`; luna curentă în `#rezultat[data-luna]`.

Capcane:
- Sumele românești „1.234,56”; separatorul se detectează după frecvență în primele 20 de rânduri.
- Ordinea regulilor contează: „TAZZ BY EMAG” trebuie să fie la restaurante, iar „STB ABONAMENT” la transport. De aceea nu folosim cuvântul-cheie „abonament”.
- Fișierele Windows-1250 se citesc cu TextDecoder, după ce încercarea UTF-8 (fatal) eșuează.
