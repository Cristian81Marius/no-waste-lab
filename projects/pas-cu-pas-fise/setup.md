# Setup – fișe de progres Pas cu Pas

## Unde se face
- Codul (generatorul și datele fictive de test) în `no-waste-lab/projects/pas-cu-pas-fise/`, commit pe `main`. E un script mic; nu are nevoie de repo separat.
- Fișele reale (PDF) în Drive, în folderul agentului Pas cu Pas (`1VrZuHLrWCR_ShsC-3m5R1hwpM8uMApzF`), nu în repo și nu în panou, pentru că sunt date despre minori.

## Unelte
- Conectorul Google Sheets, **doar citire**, pe Sheet-ul „Pas cu Pas – date” (`1e2F1CcdQ3ks0S4oBEyXt5qL1aN2n8KAlZXqBwLlaebQ`): `Analiza!AN1:AY40`, `Analiza!BN1:BX400`, `Analiza!CE1:CG10`, `Analiza!X1:AL500`, `Teste!A1:J`. Acces verificat pe 4 decembrie 2026.
- Conectorul Google Drive, doar `create_file` în folderul agentului, pentru PDF-uri.
- Python 3; HTML → PDF cu Chromium/Playwright (preinstalat în mediul cloud).

Costuri: niciunul. Conturi noi: niciunul.

## Ce trebuie să facă utilizatorul
Nimic pentru început. Decizie luată implicit: pe fișă apare doar prenumele cursantului. Dacă vrei altfel, scrie în feedback-ul ideii.
