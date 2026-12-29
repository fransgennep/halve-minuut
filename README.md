# Halve Minuut

Woordspel voor een groep: vijf woorden in dertig seconden. Speel op https://fransgennep.github.io/halve-minuut/

De woorden staan in `bron/a.txt` tot en met `e.txt` (personen, plaatsen, cultuur, dingen, van alles; elk 200). Eigen woorden staan bij `LOCAL` in `bron/cards.py`; daarvan komt er hoogstens één op een kaartje. Bijwerken: `cd bron && python3 build.py` (nodig: `pip install segno`).

## Groep (één avond)

`bron/lobby.src.js` verbindt telefoons met dezelfde groepscode via Supabase Realtime (aanwezigheid). Er worden alleen voornamen, de verdeling van de stapels en het aantal gespeelde kaartjes doorgegeven en er wordt niets bewaard. Na de start werkt het spel zonder internet. Bouwen: `npm i @supabase/realtime-js qrcode-generator esbuild` en `npx esbuild lobby.src.js --bundle --minify --format=iife --global-name=HMLobby --target=es2020 --outfile=lobby.js`.
