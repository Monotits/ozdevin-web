# Özdevin sitesi: derleme

Sayfalar elle düzenlenmez, `tools/build.py` üretir.

    python3 tools/build.py

3D sahneler (`tools/sahne.src.js`, `tools/ajanlar.src.js`) değişirse:

    npm i three esbuild
    npx esbuild tools/giris.src.js --bundle --minify --format=esm --outfile=js/sahne.js

Ajanların görünümü değişirse duran görseller de yenilenir:

    python3 tools/portre.py

## Mevzuat sayfasına belge eklemek

`tools/mevzuat.py` içindeki `BELGE` listesine bir kayıt eklenir, `KONTROL` tarihi güncellenir, derlenir.
Yalnızca Türkiye mevzuatı girer. Belge resmî kaynağından okunmadan eklenmez, bağlayıcı olup olmadığı yazılır.

## Destek ve vaka eklemek

- Destek: `tools/destek.py` içindeki `DESTEK` listesi, `DKONTROL` tarihi. Tutar ve şart kurumun kendi sayfasından okunur.
- Vaka: `tools/vaka.py` içindeki `VAKA` listesi. İlk üç vaka ana sayfada görünür.
- css ya da js değişirse `tools/build.py` içindeki `V` artırılır, sonra `python3 tools/build.py`.
- Rehber: `tools/rehber.py` içindeki metin, sayfası `tools/build.py` içinde.
