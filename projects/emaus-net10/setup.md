# Setup – Emaus pe .NET 10

## Unde se face
În repo-ul existent `Cristian81Marius/Emaus_back`, pe branch-ul `claude/nowaste-emaus-net10`, cu un PR pe care îl aprobi tu (regula pentru repo-urile existente: niciodată push pe `main`). Planul și jurnalul stau în `no-waste-lab/projects/emaus-net10/`.

## Unelte
- GitHub Actions cu `actions/setup-dotnet` (.NET 10 SDK), pentru build și teste. Rezultatele se citesc cu `gh api` (REST).
- EF Core 10 (`dotnet-ef`) pentru migrații, rulat în CI.
- Costuri: minutele GitHub Actions incluse în cont (pentru repo-uri private, contul gratuit are o cotă lunară). Proiectul ar trebui să folosească puțin din ea.

## Ce trebuie să facă utilizatorul
- [ ] **Atașează repo-ul `Emaus_back` la sesiunile agenților No waste.** Sarcinile programate primesc acces doar la repo-urile alese când au fost create. Într-un chat nou pe claude.ai, cere să fie adăugate toate repo-urile de care au nevoie agenții (`no-waste-lab`, `Emaus_back`, `Emaus_front`, `StoryForge`), apoi să fie refăcute sarcinile programate No waste în acel chat.
- [ ] **Verifică dacă GitHub Actions e pornit pe `Emaus_back`**: github.com/Cristian81Marius/Emaus_back → Settings → Actions → General → „Allow all actions”.
- [ ] *Opțional, ca agentul să compileze și singur:* pe claude.ai → Settings → Capabilities, adaugă la domeniile permise `api.nuget.org`, `nuget.org` și `builds.dotnet.microsoft.com`.
