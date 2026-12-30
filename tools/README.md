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

## Dil

Metinler kurumsal ve ölçülü yazılır.
- Kurucudan yalnızca ilk adıyla söz edilmez: "kurucu" ya da "kurucu Buğra Günay".
- Masalsı ya da konuşma dilinde kalıp kullanılmaz ("dinler", "yoran iş", "arkasında on bir ajan").
- Departman cümleleri kelime oyunu değil, sorunun açık tarifidir.
- Ajanlar kişi gibi değil, görev tanımıyla anlatılır.
- Savunma dili kullanılmaz. Dürüstlük, gizlilik ve güvenlik tekrar tekrar vurgulanmaz, bir kez ve gerektiği yerde söylenir.
- Kaynak yazmak yeterlidir, ardından "bizim projemiz değildir" ya da "rakam doğrulanamadı" türü uyarı eklenmez.
- "Bulamazsak yazarız", "şunu yapmayız" yerine ne yapıldığı ve ne teslim edildiği anlatılır.
