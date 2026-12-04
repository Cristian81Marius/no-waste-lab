# Emaus: backend care compilează, mutat pe .NET 10 – brief

Idee: `emaus-backend-net10-1796374745513` · aprobată pe 4 decembrie 2026.

## Problema
Backend-ul aplicației Emaus (`Cristian81Marius/Emaus_back`, ASP.NET Core) e pe .NET 8, care nu mai primește actualizări de securitate din 10 noiembrie 2026. Conform analizei Cercetașului, README-ul spune că n-a fost compilat niciodată. Orice ecran nou din aplicația mobilă se sprijină pe un backend nesigur.

## Pentru cine
Pentru Cristian, ca dezvoltator al aplicației Emaus, și pentru comunitatea Emaus București, care o va folosi.

## Valoarea
Un backend care se compilează, rulează testele la fiecare push și e pe .NET 10 (LTS, cu suport până în noiembrie 2028). Ecranele care lipsesc din aplicația mobilă se pot face apoi pe o bază sigură.

## În scop
- Un workflow GitHub Actions care compilează și rulează testele la fiecare push și PR.
- Repararea erorilor de compilare.
- Trecerea pe `net10.0`, cu EF Core 10 și pachetele aliniate.
- Migrațiile EF Core și un test de pornire (aplicația pornește și răspunde la un endpoint de sănătate).
- Totul pe branch-ul `claude/nowaste-emaus-net10`, cu un PR. Nimic direct pe `main`.

## În afara scopului
- Funcții noi și ecrane noi în aplicația mobilă.
- Publicarea pe un server.
- Schimbări de arhitectură, în afara celor cerute de compilare și de upgrade.

## Cum arată „gata”
1. Workflow-ul GitHub Actions e verde pe branch: build + teste pe .NET 10.
2. `dotnet ef migrations` generează migrațiile fără erori; testul de pornire trece în CI.
3. PR-ul descrie ce s-a schimbat și ce trebuie verificat de mână.
4. README-ul backend-ului are pașii de pornire locală actualizați.

## Riscuri
- Mediul cloud al agenților nu ajunge la nuget.org și builds.dotnet.microsoft.com (verificat pe 4.12.2026: proxy 403). Tot build-ul se verifică prin GitHub Actions. Fiecare încercare durează câteva minute și consumă din minutele Actions incluse în cont.
- Repo-ul nu e atașat la sesiunile agenților, așa că structura lui n-a putut fi citită. Planul e general și se ajustează în prima sesiune, după citirea README-ului.
