# Zakład utylizacji niewiedzy

**https://narzedzia.netlify.app**

Darmowe, interaktywne narzędzia do nauki geografii, biologii i przyrody dla szkoły podstawowej i liceum, po polsku i po angielsku. Autor: Bartłomiej Wrona, nauczyciel geografii i biologii.

*Free interactive tools for learning geography and biology (primary and secondary school), in Polish and English.*

## Co tu jest

- `index.html` – strona główna z listą narzędzi, zakładkami „Przyroda” (`#przyroda`, działy podstawy programowej z klas 4–6) i „Gry” (`#gry`), generatorami kart pracy i formularzem zgłoszeń.
- `geografia/` – narzędzia do geografii (współrzędne, skala i czas, mapy, poziomice, klimat, pogoda, minerały i skały, ruchy Ziemi, Układ Słoneczny i inne).
- `biologia/` – narzędzia do biologii (komórki, podział komórki, DNA, laboratorium, układy narządów, genetyka, dobór naturalny, taksonomia i inne).
- `przyroda/` – narzędzia tylko do przyrody (materia i jej przemiany).
- `krzyzowka.html` – generator krzyżówek i wykreślanek z geografii i biologii.
- `wykresy-i-tabele.html` – trener czytania wykresów i tabel.
- `img/` – grafiki strony głównej.

Każde narzędzie to jeden samodzielny plik HTML – bez instalacji i bez budowania. Generatory kart pracy to te same pliki otwierane z parametrem `?tryb=generator`, a gry będące częścią większego narzędzia – z `?tab=gra`. Księżyc i zaćmienia to część Układu Słonecznego (`?tab=ksiezyc`).

## Jak uruchomić u siebie

Wystarczy dowolny serwer plików, np.:

```bash
python3 -m http.server 8000
```

i otwarcie http://localhost:8000.

## Zgłoszenia i pomysły

Przycisk „Zgłoś błąd albo pomysł” na stronie albo zgłoszenie (Issue) w tym repozytorium. Zasady współpracy: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Licencja

- **Kod:** MIT.
- **Treści edukacyjne:** CC BY-NC-SA 4.0.
- **Ikony** (`skrypty/ikony.woff2`): [Tabler Icons](https://tabler.io/icons), licencja MIT; ikony żaby i bakterii są własne.
- **Zdjęcia:** Wikimedia Commons, autor i licencja przy każdym zdjęciu.
- **Nie są objęte licencją:** zadania z Konkursu Geograficznego i Konkursu Biologicznego województwa mazowieckiego, nazwa strony i banery oraz materiały innych autorów.

Szczegóły: [LICENSE](LICENSE).

---

This site is powered by [Netlify](https://www.netlify.com).
