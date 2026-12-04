# Plan – Emaus pe .NET 10

Planul e general, pentru că repo-ul nu putea fi citit la analiză. Prima sesiune citește README-ul și structura și ajustează etapele de mai jos (notează în HANDOFF ce a schimbat).

## [ ] Etapa 1 – Build în CI și lista erorilor
**Livrabil:** branch-ul `claude/nowaste-emaus-net10` cu `.github/workflows/build.yml` (restore, build, test, pe versiunea actuală, .NET 8), PR deschis ca draft, iar în descrierea PR-ului lista erorilor de compilare găsite.
**Criterii de acceptare:**
- workflow-ul rulează pe branch (se vede în Actions);
- lista erorilor e completă și grupată pe cauze.

## [ ] Etapa 2 – Backend-ul compilează
**Livrabil:** reparațiile minime ca proiectul să compileze pe .NET 8.
**Criterii de acceptare:** workflow-ul e verde la build. Testele existente trec sau sunt notate în PR cu motivul.

## [ ] Etapa 3 – Trecerea pe .NET 10
**Livrabil:** `net10.0` în toate proiectele, EF Core 10 și pachetele Microsoft.* aliniate, cu avertismentele de depreciere rezolvate.
**Criterii de acceptare:** workflow-ul (actualizat la SDK 10) e verde; `dotnet list package --vulnerable` nu arată nimic critic.

## [ ] Etapa 4 – Migrațiile și testul de pornire
**Livrabil:** migrațiile EF Core generate și un test de integrare care pornește aplicația (`WebApplicationFactory`) și cere un endpoint de sănătate.
**Criterii de acceptare:** workflow-ul rulează testul și e verde; migrațiile se aplică pe o bază goală în CI.

## [ ] Etapa 5 – Predarea
**Livrabil:** README-ul backend-ului actualizat (cerințe, pornire locală, migrații), PR-ul gata de review, cu ce trebuie verificat de mână.
**Criterii de acceptare:** PR-ul nu mai e draft și workflow-ul e verde; pașii din README se pot urma de la zero.
