# Setup – buget din extras

## Unde se face
- Sursa paginii (un singur fișier HTML, cu JavaScript inclus), datele fictive de test și testele, în `no-waste-lab/projects/buget-extras/`, commit pe `main`. Nu merită un repo separat: e o pagină statică.
- Pagina publicată ca artefact claude.ai (privat implicit). Linkul ajunge în `outputs`.

## Unelte
- HTML și JavaScript simplu, fără framework. Parser CSV: PapaParse de pe cdnjs, cu versiune fixă.
  *Modificat la execuție:* am scris un parser propriu, de câteva rânduri, ca pagina să nu depindă de nicio bibliotecă externă și să meargă fără rețea.
- Teste cu Playwright (preinstalat în mediul cloud): încarcă pagina, încarcă CSV-urile fictive și compară totalurile.
- Date de test: CSV-uri fictive generate în cod, după structura publică a extraselor de la BT, BCR, ING și Revolut. Nu se folosesc date reale.

Costuri: niciunul. Conturi și chei: niciuna.

## Ce trebuie să facă utilizatorul
Nimic pentru început.

Opțional, pentru extrasele PDF (etapa 4): un extras de cont cu numele și sumele modificate, ca să știu formatul băncii tale. Fără el, etapa 4 se sare.
