# HANDOFF – buget din extras

Următorul pas: etapa 1 – pagina care citește CSV-ul și arată totalurile pe categorii.

Context minim:
- Totul rulează în browser; nicio cerere în rețea după încărcare (e și criteriu de test).
- Date de test doar fictive, generate în cod, cu formatele publice ale băncilor (separator, zecimale cu virgulă, datele în format românesc).

Capcane:
- Sumele românești: „1.234,56”. Separatorul CSV poate fi „;”.
- Unele bănci pun debitul și creditul în coloane separate; altele, o singură coloană cu semn.
- Codarea poate fi Windows-1250; încearcă UTF-8, apoi Windows-1250.
- Stocarea în browser (localStorage) poate lipsi: pune fiecare acces în try/catch.
