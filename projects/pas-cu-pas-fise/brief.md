# Pas cu Pas: fișe de progres – brief

Idee: `pas-cu-pas-fise-progres-1796418784004` · aprobată pe 4 decembrie 2026.

## Problema
Agentul lunar Pas cu Pas ajustează lecțiile, dar rezultatele rămân în Sheet și în raportul pentru mentor. Cursanții nu au o pagină simplă care să le arate ce au reușit, iar rezumatul pentru fiecare se scrie de mână.

## Pentru cine
Pentru fiecare cursant (Sefora, Emanuel, Ilie, Cristi) și pentru Cristian, ca mentor, la apelul lunar.

## Valoarea
O fișă de o pagină pe cursant: ce lecții a terminat, cum i-a mers pe fiecare materie, notele la teste și ce urmează. Se poate printa sau arăta pe telefon și se refac în câteva minute în fiecare lună.

## În scop
- Un generator care citește din Sheet-ul „Pas cu Pas – date” (doar citire) și face fișa în HTML și PDF (A4, o pagină).
- Fișe pentru cursanții activi în luna aleasă; la Emanuel, text mare și propoziții scurte.
- Comparația cu luna trecută (mai bine / la fel / mai greu), pe materie.
- Fișele se salvează în folderul agentului Pas cu Pas din Drive, nu în repo.

## În afara scopului
- Orice scriere în Sheet sau schimbare a lecțiilor (rămâne treaba agentului lunar).
- Trimiterea fișelor către cursanți; le trimite Cristian.
- Diagnosticele din raportul pentru mentor („prea ușor”, „grabă”) nu apar pe fișă. Fișa e încurajatoare și concretă.

## Cum arată „gata”
1. Pentru fiecare cursant activ există un PDF de o pagină A4, în folderul agentului din Drive.
2. Cifrele de pe fișă (sesiuni, procent corecte, note) se potrivesc cu tab-urile Analiza și Teste: verificare pe 3 valori pentru fiecare fișă.
3. Generatorul rulează din nou pentru altă lună cu o singură comandă și e descris în README.
4. Pe fișă nu apar date despre sănătate, intelect sau diagnostice.

## Riscuri și date personale
- Datele sunt despre minori. În repo stau doar codul și date fictive de test; fișele reale stau doar în Drive-ul lui Cristian.
- Structura Sheet-ului se poate schimba (versiunile aplicației); generatorul citește doar tab-urile Analiza, Teste și Plan, pe intervalele documentate în skill-ul `pas-cu-pas-plan-adaptiv`.
