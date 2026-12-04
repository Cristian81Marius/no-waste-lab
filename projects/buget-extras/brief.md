# Buget lunar din extrasul de cont – brief

Idee: `buget-din-extras-1796374767227` · aprobată pe 4 decembrie 2026.

## Problema
Uneltele de buget începute (Money Manager, MLL_BankStatementAnalyzer) nu sunt folosibile azi: una merge doar cu date fictive, cealaltă cere o cheie API plătită. Nu ai o privire rapidă asupra cheltuielilor lunii.

## Pentru cine
Pentru Cristian (și familie), o dată pe lună.

## Valoarea
O pagină în care tragi extrasul de cont (CSV) și vezi în două minute: cât ai cheltuit pe fiecare categorie, cum stai față de luna trecută și ce abonamente se repetă. Totul rulează în browser: datele nu pleacă nicăieri și nu costă nimic.

## În scop
- Pagina publicată ca artefact; citește fișierul local, fără server și fără cheie API.
- CSV de la băncile românești uzuale. Pagina recunoaște coloanele după antet, iar dacă nu le recunoaște, le alegi tu (dată, descriere, sumă).
- Categorii automate după cuvinte-cheie (magazine, utilități, combustibil, abonamente…), pe care le poți corecta. Corecturile se țin minte în browser.
- Abonamentele care se repetă (aceeași sumă și același comerciant, lunar) și comparația cu luna trecută.

## În afara scopului
- Conectarea directă la bancă (Open Banking).
- Extrasele PDF, la început. Pot veni într-o etapă opțională, după un exemplu anonimizat.
- Bugete-țintă, alerte, mai mulți utilizatori.

## Cum arată „gata”
1. Cu un CSV fictiv în fiecare format suportat, totalurile pe categorii de pe pagină sunt egale cu cele calculate separat, în testul automat.
2. Un CSV cu antet necunoscut se poate folosi după ce alegi coloanele.
3. Abonamentele lunare din datele de test sunt găsite toate, fără alarme false la cumpărăturile obișnuite.
4. Pagina nu face nicio cerere în rețea după încărcare (verificat în test).
5. README: cum descarci CSV-ul din aplicația băncii și cum folosești pagina.

## Riscuri
- Formatele băncilor diferă și se schimbă; de aceea există alegerea manuală a coloanelor.
- Categorisirea după cuvinte-cheie greșește la comercianții necunoscuți; corecturile se țin minte.
- Nu am putut citi repo-urile Money Manager și MLL_BankStatementAnalyzer (nu sunt atașate), deci categoriile se fac de la zero.
