"""Türkiye'deki yapay zekâ mevzuatı ve resmî rehberler. Yeni belge = BELGE listesine bir kayıt.
Kural: yalnızca kaynağı resmî siteden okunmuş belge girer, metin kendi cümlemizdir, bağlayıcı olup olmadığı yazılır.
Yurt dışı düzenlemesi eklenmez. Her eklemede KONTROL tarihi güncellenir."""
MEVZUAT='yapay-zeka-mevzuati.html'
KONTROL=('2026-12-30','30 Aralık 2026')
KV_='https://www.kvkk.gov.tr/Icerik/'
# id, ad, kurum, tarih(iso), tarih, tür, bağlayıcı mı, kimi ilgilendirir, ne diyor[], işletmede karşılığı, bağlantı
BELGE=[
('is-yerinde','İş Yerlerinde Üretken Yapay Zekâ Araçlarının Kullanımı','KVKK','2026-03-05','5 Mart 2026','Rehber','Yol gösterir','Çalışanı ChatGPT benzeri araç kullanan her işletme',[],'',KV_+'8674/is-yerlerinde-uretken-yapay-zeka-araclarinin-kullanimi'),
('etken','Etken Yapay Zekâ (Agentic AI)','KVKK','2026-03-12','12 Mart 2026','Rehber','Yol gösterir','İşi adım adım kendisi yürüten yapay zekâ ajanı kuran ya da kullananlar',
 ['İnsanın hangi aşamada devreye gireceği baştan yazılmalı.','Ajanın hangi veriye erişeceği ve hangi kararı verebileceği insan tarafından belirlenmeli, bu sınırlar denenmeli.','İlk adımdaki küçük bir hata sonraki adımlara taşınıp büyüyebilir. Bu yüzden adımlar geriye dönük izlenebilmeli.','Sistemi geliştiren ile kullanan arasında görev ve sorumluluk netleşmeli.'],
 'Ajan siparişi okuyup ERP’ye taslak açabilir. Hangi tutarın üstünde ya da hangi belirsizlikte durup soracağı, kurulumdan önce yazılı olmalı.',KV_+'8683/etken-yapay-zeka-agentic-ai'),
('on-bes-soru','Üretken Yapay Zekâ ve Kişisel Verilerin Korunması Rehberi (15 Soruda)','KVKK','2025-11-24','24 Kasım 2025','Rehber','Yol gösterir','Yapay zekâya kişisel veri giren her iş: müşteri, aday, çalışan',
 ['Yurt dışındaki bir yapay zekâ hizmetiyle kişisel veri dışarı gidiyorsa Kanun’un 9. maddesine uyulmalı.','Veri sorumlusunun kim olduğunu sözleşmedeki unvan tek başına belirlemez. Kararı fiilen kimin verdiğine bakılır.','Sohbet botuyla konuşan kişi, karşısındakinin yapay zekâ olduğunu açıkça bilmeli.','İşlem kayıtları güvenli ve denetlenebilir biçimde tutulmalı.'],
 'Web sitenizde ya da WhatsApp’ta yapay zekâ cevap veriyorsa bunu ilk mesajda söyleyin. Aydınlatma metninize de ekleyin.',KV_+'8547/uretken-yapay-zeka-ve-kisisel-verilerin-korunmasi-rehberi-15-soruda'),
('tavsiyeler','Yapay Zekâ Alanında Kişisel Verilerin Korunmasına Dair Tavsiyeler','KVKK','2021-09-15','15 Eylül 2021','Tavsiye','Yol gösterir','Yapay zekâ çözümü geliştiren, satan ve satın alma kararı verenler',
 ['Aynı sonuca kişisel veri olmadan ulaşılabiliyorsa veri anonimleştirilmeli.','Kimin veri sorumlusu, kimin veri işleyen olduğu projenin başında belirlenmeli.','Yüksek risk görülüyorsa önce mahremiyet etki değerlendirmesi yapılmalı.','Karar sürecinde insanın yeri olmalı, kişi sistemin önerisine uymamakta serbest kalmalı.'],
 'Geciken siparişin nedenini ararken müşterinin adına çoğu zaman gerek yoktur. Müşteri kodu yeter.',KV_+'7048/Yapay-Zeka-Alaninda-Kisisel-Verilerin-Korunmasina-Dair-Tavsiyeler'),
('kanun-6698','6698 sayılı Kişisel Verilerin Korunması Kanunu','TBMM','2016-04-07','7 Nisan 2016, son büyük değişiklik 2024','Kanun','Bağlayıcı','Kişisel veri işleyen herkes, yapay zekâ kullansın ya da kullanmasın',
 ['9. madde: Yurt dışına aktarım yeterlilik kararı, uygun güvence ya da sınırlı istisna ister. KVKK’nın sayfasına göre yeterli sayılan ülke henüz ilan edilmedi. Güvencelerden biri, Kurul’un yayımladığı standart sözleşmeyi imzalayıp bildirmektir.','10. madde: Verisi alınan kişiye amaç, aktarım, hukuki sebep ve hakları anlatılır.','11. madde: Kişi, yalnızca otomatik analizle aleyhine çıkan sonuca itiraz edebilir.','12. madde: Veriyi sizin adınıza başkası işlese de güvenlik tedbirlerinden onunla birlikte sorumlusunuz.'],
 'Yapay zekâ hizmeti aldığınız firmaya verinin nerede işlendiğini ve kimlere gittiğini yazılı sorun. Sorumluluk sözleşmeyle tümüyle devredilmez.','https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=6698&MevzuatTur=1&MevzuatTertip=5'),
('eylem-plani','Türkiye Yapay Zekâ Eylem Planı (2026-2030), 2026/9 sayılı Genelge','Cumhurbaşkanlığı','2026-08-18','18 Ağustos 2026','Genelge','Kamu kurumlarını görevlendirir','Doğrudan kamu kurumları. İşletmeler için yön gösterir',
 ['Planın uygulanmasında kamu kurumlarına görev verir.','Farkındalık, nitelikli insan kaynağı, veri ve hesaplama altyapısı ile uygulamaların yaygınlaşması hedefler arasındadır.'],
 'Bugün işletmenize yeni bir yükümlülük getirmez. Sonradan çıkabilecek destek ve düzenlemelerin yönünü gösterir.','https://www.resmigazete.gov.tr/eskiler/2026/08/20260818-8.pdf'),
]
OZET=[('Yapay zekâya özel bir kanun yok.','30 Aralık 2026 itibarıyla yürürlükte böyle bir kanuna rastlamadık. Meclis’e sunulan teklifler var, kanunlaşmadılar.','eylem-plani','Eylem planı'),
('Kişisel veri varsa 6698 geçerli.','Kanun, kullanılan teknolojiden bağımsız olarak uygulanır. Ad, telefon ya da özgeçmiş yapay zekâya giriyorsa aynı kurallar geçerlidir.','kanun-6698','Kanun ne istiyor?'),
('KVKK toptan yasak önermiyor.','Mart 2026 rehberi toptan yasağın gerçekçi sonuç vermeyeceğini söylüyor. Önerdiği yol, kuralını yazmak.','is-yerinde','Rehberin incelemesi')]
RISK=[('Denetlenebilirlik','Hangi veriyle, hangi gerekçeyle bu sonuca varıldı? Kayıt yoksa sonradan bulunamaz.'),
('Karar kalitesi','Araç yanlış ya da taraflı cevap verebilir. Kontrol edilmeyen cevap işe hata olarak girer.'),
('Ticari sır','Tasarım, kaynak kod ya da strateji dışarıdaki bir araca yazıldığında üzerindeki kontrol zayıflar.'),
('İtibar','Doğrulanmamış metin müşteriye gittiğinde güven kaybettirir.'),
('Siber güvenlik','Kişisel cihaz ve denetlenmeyen bağlantı, saldırıya açık alanı büyütür.'),
('Kişisel veri','Müşteri ya da çalışan bilgisi hukuka aykırı biçimde işlenebilir, başkasının eline geçebilir.')]
OLUR=['Fikir üretmek, başlık ve taslak denemek','Bir metnin dilini düzeltmek','İnternette zaten açık olan bir konuyu özetletmek']
OLMAZ=['Müşteri dosyası ve iç yazışma','Personel ve aday bilgisi','Teknik resim, ürün tasarımı, kaynak kod, ticari sır']
ADIM=[('Mevcut durumu belirleyin.','Kim, hangi aracı, hangi iş için kullanıyor?'),
('Aracı seçin.','Kullanılacak araçları işletme belirlesin, erişimi göreve göre versin.'),
('Bir sayfa kural yazın.','Ne yazılabilir, ne yazılamaz, çıkan sonuç nerede kullanılır?'),
('Kontrol edeni belirleyin.','Müşteriye, kayda ya da karara giden her çıktıyı bir insan okusun.'),
('Ekibi bilgilendirin.','Kuralı duyurun, örneklerle açıklayın ve soruların iletileceği kişiyi belirleyin.')]
MSSS=[('Gölge yapay zekâ nedir?','Çalışanların, işletmenin bilgisi, onayı ya da kontrolü olmadan işte yapay zekâ aracı kullanmasıdır. KVKK, Mart 2026 tarihli rehberinde bunun birçok kuruluşta günlük hayatın parçası olduğunu belirtiyor.'),
('Çalışanlarım ChatGPT gibi araçları işte kullanabilir mi?','Kullanabilir, bunu toptan yasaklayan bir kural bulmadık. Kişisel veri girilecekse 6698 sayılı Kanun’a uymak gerekir. KVKK, hangi aracın hangi işte ve hangi bilgiyle kullanılacağını yazılı bir kurala bağlamayı öneriyor.'),
('ChatGPT’ye müşteri bilgisi yazmak yurt dışına veri aktarımı sayılır mı?','Hizmet sağlayıcı yurt dışındaysa ve yazdığınız metin kişisel veri içeriyorsa sayılabilir. KVKK’nın 15 soruluk rehberi, böyle bir aktarımın Kanun’un 9. maddesine uygun yapılması gerektiğini söylüyor. En kolay önlem kişisel veriyi hiç yazmamaktır. Yazılması gerekiyorsa yerel model ya da standart sözleşme gibi yollar değerlendirilir.'),
('KVKK’nın yapay zekâ rehberleri bağlayıcı mı?','Rehber ve tavsiyeler kanun değildir, yol gösterir. Dayandıkları 6698 sayılı Kanun ise bağlayıcıdır. Rehberde anlatılan bir risk gerçekleşirse, örneğin müşteri bilgisi yetkisiz birinin eline geçerse, uygulanacak olan Kanun’dur.'),
('Türkiye’de yapay zekâ kanunu ne zaman çıkacak?','Bilinmiyor. Meclis’e sunulmuş teklifler var, yürürlüğe giren yok. Yeni bir düzenleme yayımlandığında bu sayfaya ekleyeceğiz.')]
