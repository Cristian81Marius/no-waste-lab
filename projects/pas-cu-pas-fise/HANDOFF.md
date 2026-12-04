# HANDOFF – fișe de progres Pas cu Pas

Făcut: etapa 1 (în review).
- `fisa.py` calculează cifrele (`calculeaza`) și scrie HTML + PDF A4 (Playwright).
- `python3 -B test_fisa.py --pdf` trece pe datele fictive din `date_test.json`.
- Prima fișă reală (perioada 24.11–4.12.2026) e în folderul agentului Pas cu Pas din Drive. Cifrele ei au fost verificate de mână față de Sheet. Datele reale nu se trec aici.

Următorul pas: etapa 2.
- Fișele pentru toți cursanții activi (`--toti`).
- Text mare (`text_mare`, 16 pt) pentru cursantul care are nevoie.
- Comparația cu perioada anterioară.

Cum refaci exportul (doar citire din Sheet; ID-ul e în skill-ul `pas-cu-pas-plan-adaptiv`):
- `Analiza!A1:Q400` → „sesiuni”; `Analiza!X1:AL300` → „blocuri”; `Teste!A1:I200` → „teste”, fără coloana `poze`;
- plus `nume` și `text_mare`, ca în `date_test.json`;
- fișierul stă în directorul temporar al sesiunii, **nu** în repo.

Capcane:
- Programul a început pe 24.11.2026; înainte nu există date.
- Evaluările de început (`*-eval*`) nu intră în procente; apar doar ca „gata”.
- Nimic nu se scrie în Sheet. PDF-urile se urcă în Drive, în folderul agentului, cu `create_file` și `disableConversionToGoogleType: true`.
- În repo și în panou nu intră cifre, note sau linkuri ale fișelor reale (sunt date despre minori).
