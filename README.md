# 🎄 Északi-sarki Ajándékfelhő – tanulói indulóprojekt

**Cél:** kitalált ajándékcsomagok státuszát megjelenítő, GitHub Pages-en publikált oldal, GitHub Actions CI/CD és Google Drive mentéssel.

## Tartalom
- `site/` – GitHub Pages-re publikálandó statikus HTML/CSS/JS/JSON.
- `tools/validate.py` – státuszadatok automatikus ellenőrzése.
- `tools/check_html.py` – alap HTML-ellenőrzés.
- `.github/workflows/cloud.yml` – teszt és Pages-publikálás.
- `docs/` – tervezési dokumentáció és órák között megmaradó napló.

## Indulás
1. Hozzon létre egy **publikus** GitHub tárolót, pl. `eszaki-sark-felho`.
2. Töltse fel a ZIP **kicsomagolt tartalmát** a tároló gyökerébe (ne a ZIP-et töltse fel egyetlen fájlként).
3. **Settings → Pages → Source: GitHub Actions.**
4. **Actions** fülön ellenőrizze, hogy a teszt és a Pages-publikálás sikeres-e.
5. Nyissa meg a megjelenő GitHub Pages URL-t.
6. Végezze el a tanulói feladatlap 10 modulját és a `TODO` megjelölésű fejlesztéseket.

**Biztonság:** kizárólag fiktív adatok használhatók. A publikus GitHub repóba és weboldalra tilos valódi gyermekadatot, jelszót vagy API-kulcsot feltölteni.

**Fontos:** az oldalon a keresés, státuszszűrő és JSON-export kezdetben szándékosan hiányos. A feladat során ezeket kell befejezni. A Github Pages statikus: a böngészős oldal nem ment vissza automatikusan a JSON-fájlba. Módosítás Git commit útján történik.
