# HANDOFF – Emaus pe .NET 10

Următorul pas: etapa 1 – build în CI și lista erorilor. **Blocat** până e atașat `Emaus_back` la sesiunile agenților (vezi `setup.md`).

Context minim:
- .NET 8 nu mai e suportat din 10.11.2026; .NET 10 e LTS, cu suport până în noiembrie 2028.
- Din mediul cloud, nuget.org și builds.dotnet.microsoft.com dau 403 la proxy (verificat 4.12.2026). Build-ul se face doar în GitHub Actions.

Capcane:
- Niciodată push pe `main` în `Emaus_back`. Doar branch-ul `claude/nowaste-emaus-net10` și PR.
- `gh` merge doar cu `gh api` (REST). Rezultatele CI se citesc cu `repos/{owner}/{repo}/actions/runs?branch=...`.
- Nu pune secrete (connection strings reale) în workflow. Pentru teste, SQLite în memorie sau un container de bază de date în CI.
