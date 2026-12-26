# Özdevin sitesi: derleme

Sayfalar elle düzenlenmez, `tools/build.py` üretir.

    python3 tools/build.py

3D sahneler (`tools/sahne.src.js`) değişirse:

    npm i three esbuild
    npx esbuild tools/sahne.src.js --bundle --minify --format=esm --outfile=js/sahne.js
