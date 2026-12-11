# Északi-sarki felhő – tervezési dokumentáció

## Szolgáltatási modell
- GitHub repository = távoli verziókezelt forráskód-tárhely
- GitHub Actions = felhőben végzett tesztelés/automatizálás
- GitHub Pages = statikus webtárhely
- Google Drive = külön szolgáltatón tárolt biztonsági másolat

## Adatút
1. Tanuló módosítja a kódot vagy az ajandekok.json fájlt.
2. Git commit / push a GitHub tárolóba.
3. GitHub Actions ellenőrzi a JSON-t és a fájlokat.
4. Csak sikeres ellenőrzés után történik Pages-publikálás.
5. A böngésző HTTPS-en tölti le a HTML/CSS/JS/JSON fájlokat.

## Biztonsági döntések
- Csak fiktív adatok; nincs valódi személyes adat.
- Jelszavak, tokenek, API-kulcsok soha nem kerülnek a repóba.
- A projekt nyilvános, tehát a repó valamennyi fájlja megtekinthető.
- Drive-mentés korlátozott hozzáféréssel.


Tanuló / VS Code → git commit → git push
         ↓
GitHub repository → GitHub Actions validate
         ↓ sikeres ellenőrzés a main ágon
GitHub Pages → HTTPS → böngésző
 
Külön mentési ág: GitHub forrás ZIP → Google Drive


1) tantermi gép letörlése → GitHub push; 
2) hibás JSON → Python-validálás és CI; 
3) illetéktelen hozzáférés → nem publikált jelszavak + Drive Restricted. 

A weboldalon kizárólag fiktív csomagadatok szerepelnek. A repo Public, ezért valódi személyes adat és titok nem tehető bele.