# Özdevin sitesi: derleme

Sayfalar elle düzenlenmez, `tools/build.py` üretir.

    python3 tools/build.py

3D sahneler (`tools/sahne.src.js`, `tools/ajanlar.src.js`) değişirse:

    npm i three esbuild
    npx esbuild tools/giris.src.js --bundle --minify --format=esm --outfile=js/sahne.js

Ajanların görünümü değişirse duran görseller de yenilenir:

    python3 tools/portre.py
