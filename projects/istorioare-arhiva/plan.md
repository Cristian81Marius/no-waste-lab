# Plan – arhiva Istorioare

## [ ] Etapa 1 – Lista episoadelor și pagina în română
**Livrabil:** `episoade.json` cu episoadele publicate (din lista dată de utilizator) și pagina-arhivă publicată ca artefact, în română.
**Criterii de acceptare:**
- fiecare episod din listă apare pe pagină, cu titlu, temă, rezumat de cel mult două rânduri și linkurile lui;
- `python3 verifica.py episoade.json` trece (câmpuri obligatorii, fără dubluri, linkuri https);
- pagina arată bine la 375 px lățime (captură de ecran).

## [ ] Etapa 2 – Engleza, temele și căutarea
**Livrabil:** comutator RO/EN, filtru după temă și căutare după cuvânt.
**Criterii de acceptare:**
- toate episoadele au titlu și rezumat în engleză;
- filtrul și căutarea funcționează (test cu Playwright: o căutare și un filtru dau rezultatele așteptate).

## [ ] Etapa 3 – Predarea
**Livrabil:** `README.md`: cum adaugi un episod nou (o intrare în `episoade.json` + republicare) și unde pui linkul paginii.
**Criterii de acceptare:**
- o sesiune nouă poate adăuga un episod doar din README;
- linkul paginii e în pagina proiectului din panou.
