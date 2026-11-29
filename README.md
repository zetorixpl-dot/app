# Plan dnia

Plan zajęć (Elektrotechnika PB, I rok) i plan dnia na iPhone'a. Działa jako aplikacja webowa:
otwórz stronę w Safari → Udostępnij → „Do ekranu początkowego”.

- `index.html`: cała aplikacja (HTML, CSS, JS, bez bibliotek). Dane zapisują się w telefonie.
- `zrodlo/app.html`: źródło; `python3 zrodlo/build.py` buduje `dist/`, który trafia do głównego katalogu.
- Plan zajęć: stała `RAW` w kodzie (`data|od|do|przedmiot|typ|sala`).
