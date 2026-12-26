# Sitenin metinleri. Sayfa kurgusu build.py içinde.
DEPT=[ # id, ad, bir cümle, [(sorun, açıklama)], [çözüm], ölçü
('satis','Satış ve teklif','Teklif hazırlanana kadar müşteri başkasına gidiyor.',
 [('Teklif günlerce bekliyor','Şartname okunuyor, eski projeler aranıyor, maliyet elle toplanıyor.'),('Eski teklifler kayıp','Benzer iş daha önce fiyatlanmış ama kimse dosyayı bulamıyor.'),('Takip kişiye bağlı','Gönderilen teklifin akıbeti, teklifi verenin hafızasında.')],
 ['Şartnameyi okuyup özetleyen, benzer eski işleri bulan ve teklif taslağını hazırlayan asistan','Cevapsız kalan teklifleri hatırlatan otomatik takip'],'Talepten teklife geçen süre'),
('satinalma','Satın alma','Aynı fiyat, üç tedarikçiye üç ayrı e-postayla soruluyor.',
 [('Teklif toplamak yavaş','Her kalem için tek tek yazılıyor, dönen cevaplar elle tabloya giriliyor.'),('Termin sürprizi','Gecikme, malzeme gelmeyince fark ediliyor.'),('Karşılaştırma zor','Birim, vade ve nakliye farkları gözden kaçıyor.')],
 ['Tedarikçilere talep gönderen, gelen cevapları tek tabloda karşılaştıran akış','Termin tarihi yaklaşan siparişler için otomatik hatırlatma'],'Sipariş başına harcanan saat'),
('uretim','Planlama ve üretim','Plan sabah yapılıyor, öğlene kadar değişiyor.',
 [('Plan Excel’de yaşıyor','Değişen sipariş plana elle işleniyor, herkes farklı sürüme bakıyor.'),('Durum telefonla öğreniliyor','“Bu iş hangi aşamada?” sorusu günde defalarca soruluyor.'),('Duruş nedeni kayıt dışı','Aynı arıza tekrar ediyor, geçmişi kimse göremiyor.')],
 ['Sipariş, stok ve iş emrini tek ekranda birleştiren günlük plan özeti','Sahadan gelen kısa notu kayda çeviren duruş ve arıza defteri'],'Plan değişikliğinin sahaya ulaşma süresi'),
('kalite','Kalite','Kayıt var, ama aranınca bulunmuyor.',
 [('Form yükü','Ölçüm önce kâğıda, sonra bilgisayara yazılıyor.'),('Uygunsuzluk tekrar ediyor','Eski düzeltici faaliyetler yeni hatada akla gelmiyor.'),('Denetim telaşı','Belgeler denetimden önceki hafta toplanıyor.')],
 ['Kâğıt formu okuyup sisteme işleyen belge okuma','Yeni hatada benzer geçmiş kayıtları getiren kalite hafızası'],'Kayıt başına elle giriş süresi'),
('depo','Depo ve sevkiyat','Ürün rafta, bilgisi başka yerde.',
 [('Stok tutmuyor','Giriş ve çıkış geç işleniyor, sayım farkı ay sonunda çıkıyor.'),('Sevk evrakı elle','İrsaliye, etiket ve çeki listesi ayrı ayrı hazırlanıyor.'),('Müşteri arıyor','“Yükümüz çıktı mı?” sorusuna telefonla cevap veriliyor.')],
 ['Siparişten sevk evrakını üreten akış','Yük çıkınca müşteriye kendiliğinden giden durum bildirimi'],'Sevkiyat başına evrak süresi'),
('disticaret','Dış ticaret','Bir harf hatası, yükü gümrükte bekletiyor.',
 [('Aynı veri beş belgede','Fatura, çeki listesi ve menşe belgesi baştan yazılıyor.'),('Kurallar değişiyor','Ülkeye göre istenen belge listesi kişinin bilgisine bağlı.'),('Yazışma yükü','Gümrük müşaviri, nakliyeci ve müşteri ayrı ayrı bilgilendiriliyor.')],
 ['Tek siparişten bütün evrak setini hazırlayan ve tutarsızlığı işaretleyen akış','Yabancı dildeki müşteri yazışmaları için taslak cevap'],'Evrakta düzeltme sayısı'),
('muhasebe','Muhasebe ve finans','Ay sonu geliyor, herkes bekliyor.',
 [('Eşleştirme elle','Fatura, irsaliye ve sipariş göz kontrolüyle karşılaştırılıyor.'),('Tahsilat gecikiyor','Vadesi geçen alacak, liste çıkarılınca görülüyor.'),('Rapor bir gün alıyor','Yönetim raporu farklı dosyalardan derleniyor.')],
 ['Fatura, irsaliye ve siparişi eşleştirip yalnızca farkları gösteren kontrol','Kendiliğinden hazırlanan aylık yönetim raporu'],'Ay sonu kapanış süresi'),
('ik','İnsan kaynakları','Aynı soru, her hafta başka birinden geliyor.',
 [('Evrak trafiği','İzin, avans ve belge talepleri mesajla dolaşıyor.'),('İşe alışma uzun','Yeni gelen, işi bilen kişinin boş vaktini bekliyor.'),('Bilgi kişide kalıyor','Usta izne çıkınca iş yavaşlıyor.')],
 ['Prosedürden cevap veren şirket içi soru asistanı','Ustanın anlattığını adım adım iş talimatına çeviren kayıt'],'Yeni çalışanın tek başına çalışmaya başlama süresi'),
('yonetim','Yönetim','Karar var, dayanağı üç ayrı dosyada.',
 [('Resim geç geliyor','Sorun, fatura ya da şikâyet geldiğinde görülüyor.'),('Toplantı rapor okumakla geçiyor','Rakamı toplamak, konuşmaktan uzun sürüyor.'),('İş takibi elden','Kimin neyi beklediği ancak sorunca anlaşılıyor.')],
 ['Sabah gelen, yalnızca sapmaları gösteren günlük özet','Departmanlar arasında bekleyen işleri gösteren tek liste'],'Bir sorunun fark edilme süresi'),
]
SEKTOR=[ # id, ad, öncelik, neden
('makine','Makine ve otomotiv yan sanayi',['satis','satinalma','kalite'],'Her iş siparişe özel olduğu için teklif, malzeme listesi ve teslim dosyası her seferinde yeniden hazırlanır.'),
('gida','Gıda ve tarım ihracatı',['disticaret','kalite','depo'],'Ürün bekleyemez. İhracat evrakı, sertifika ve izlenebilirlik aynı hızda ilerlemek zorundadır.'),
('lojistik','Lojistik ve gümrük',['disticaret','muhasebe','depo'],'İşin kendisi belgedir: her yük için beyan, fatura ve durum bilgisi elden geçer.'),
('tekstil','Tekstil ve hazır giyim',['satinalma','uretim','satis'],'Numune, termin ve kumaş tedariki aynı takvime sığmak zorundadır.'),
]
HIZMET=[ # id, ad, süre, giriş, [ne yapılır], çıktı
('analiz','Sektör analiz raporu','Ücretsiz · ilk dönüşte','Bize yazdığınızda, görüşmeden önce firmanıza göre hazırlanmış raporu gönderiyoruz.',['Sektörünüzde sık yaşanan süreç sorunları','Her soruna uygulanabilecek çözüm','Verinin hassasiyetine göre kurulum önerisi'],'Firmanıza özel yazılı rapor'),
('kesif','Süreç keşfi ve ölçüm','Sabit fiyat · 2 hafta','Ekiplerinizle yerinde çalışıp en çok saat kaybettiren tek noktayı rakamla buluyoruz.',['Departman görüşmeleri ve iş takibi','Hangi işe haftada kaç saat gittiğinin ölçümü','Beklenen kazanç ve öncelik sırası'],'Süreç haritası ve kazanç hesabı'),
('gelistirme','Otomasyon geliştirme','Proje · 4–8 hafta','Bulunan noktaya özel çözümü ERP’nize, e-postanıza ve dosyalarınıza bağlayarak kuruyoruz.',['Sizin verinizle doğruluk testi','Mevcut sistemlere bağlantı','Ekibinizle birlikte devreye alma'],'Çalışan sistem, önce ve sonra ölçümü'),
('izleme','İzleme ve genişletme','Aylık · adım adım','Kazanç görüldüyse sıradaki soruna geçiyoruz. Kurulanı izliyor, yenilikleri işinize uyarlıyoruz.',['Hata ve sapma takibi','Model ve maliyet iyileştirmesi','Bir sonraki sürecin seçimi'],'Aylık durum raporu'),
]
COZUM=[('Belge okuma','Fatura, irsaliye, şartname ve formu okuyup sisteme işler.'),('Teklif asistanı','Benzer eski işleri bulur, taslak teklifi hazırlar.'),('Şirket hafızası','Prosedür, proje ve yazışmalardan kaynak göstererek cevap verir.'),('ERP bağlantısı','Logo, Mikro, Netsis gibi sistemlere elle giriş yapmayı azaltır.'),('Otomatik rapor','Rakamı toplar, yalnızca sapmaları öne çıkarır.'),('İş takibi','Departmanlar arasında bekleyen işi görünür kılar, hatırlatır.')]
VERI=[('bulut','Bulut','Hassas olmayan işler','Güncel ve güçlü modeller kullanılır. Kişisel veri ve firma bilgisi gönderilmeden önce maskelenir.',['En hızlı kurulum','Düşük başlangıç maliyeti']),
('hibrit','Hibrit','Çoğu işletme için doğru cevap','Tasarım, maliyet ve personel verisi şirket içindeki modelde işlenir, geri kalanı bulutta.',['Hassas veri şirketten çıkmaz','Kalite ve maliyet dengesi']),
('yerel','Tam yerel','Veri hiç dışarı çıkmaz','Açık kaynak modeller kendi sunucunuzda çalışır. Donanımı boyutlandırır, kurulumu ve bakımı yaparız.',['İnternet bağlantısı gerekmez','Donanım yatırımı gerektirir'])]
AJAN=[ # id, birim, ad, tek cümle, yetkinlikler, alır, verir, sınır
('koordinator','','Koordinatör','İşi parçalara böler, doğru ajana verir, geleni denetler.',['İş bölme ve sıralama','Ajanlar arası devir','Çelişki yakalama'],'Kurucunun onayladığı hedef','Görev planı ve birleştirilmiş sonuç','Kapsamı kendi başına değiştiremez.'),
('surec','Keşif','Süreç Analisti','Görüşme notlarından işin gerçek akışını çıkarır.',['Görüşme çözümleme','Süreç haritası','Darboğaz tespiti'],'Görüşme notu, örnek evrak','Adım adım süreç haritası','Kişi değil süreç değerlendirir.'),
('sektor','Keşif','Sektör Araştırmacısı','Sektörün ortak sorunlarını ve kurallarını güncel kaynaktan toplar.',['Kaynak tarama','Mevzuat takibi','Rakip ve örnek çözüm karşılaştırma'],'Sektör, ölçek, bölge','Kaynaklı sektör analizi','Kaynağı olmayan bilgiyi rapora koymaz.'),
('olcum','Keşif','Ölçüm Uzmanı','İşin kaç saat aldığını hesaplar, kazancı rakama döker.',['Zaman ölçümü','Önce ve sonra karşılaştırması','Kazanç hesabı'],'İş kayıtları, örneklem','Saat ve maliyet tablosu','Tahmini, ölçülmüş gibi yazmaz.'),
('mimar','Geliştirme','Çözüm Mimarı','Sorunu çözen en sade kurguyu tasarlar.',['Sistem tasarımı','Model seçimi','Maliyet hesabı'],'Süreç haritası ve hedef','Teknik plan','Gereğinden karmaşık çözüm önermez.'),
('entegrasyon','Geliştirme','Entegrasyon Geliştirici','ERP, e-posta ve dosyaları birbirine bağlar.',['ERP bağlantısı','Veri dönüştürme','Hata yönetimi'],'Teknik plan, test ortamı','Çalışan bağlantı','Canlı sisteme onaysız yazmaz.'),
('belge','Geliştirme','Belge Uzmanı','Fatura, şartname ve formu okunur veriye çevirir.',['Belge okuma','Alan çıkarma','Tutarsızlık işaretleme'],'PDF, tarama, fotoğraf','Kontrol edilebilir veri','Emin olmadığı alanı insana sorar.'),
('test','Güvence','Test Denetçisi','Sonucu sizin gerçek örneklerinizle sınar.',['Doğruluk testi','Uç durum denemesi','Geriye dönük kontrol'],'Çözüm ve örnek veriler','Doğruluk raporu','Kendi geçirmediği işi yayına bırakmaz.'),
('guvenlik','Güvence','Veri Güvenliği Denetçisi','Hangi verinin nereye gittiğini kontrol eder.',['Kişisel veri maskeleme','Erişim kontrolü','KVKK kontrol listesi'],'Veri akışı','Uygunluk notu','Hukuki görüş vermez, riski işaretler.'),
('nobet','Takip','İzleme Nöbetçisi','Kurulan sistemi sürekli izler, sapmayı haber verir.',['Hata izleme','Sapma uyarısı','Maliyet takibi'],'Sistem kayıtları','Uyarı ve durum özeti','Sorunu gizlemez, insana iletir.'),
('rapor','Takip','Rapor Yazarı','Teknik sonucu yöneticinin okuyacağı dile çevirir.',['Sade anlatım','Tablo ve grafik','Aylık özet'],'Ölçüm ve test sonuçları','Yönetici raporu','Rakamı yuvarlayıp süslemez.'),
]
AKIS=[('kurucu','Talep gelir. Buğra dinler, hedefi belirler.'),('koordinator','Koordinatör işi parçalara böler.'),('surec','Süreç Analisti teklifin bugün nasıl hazırlandığını çıkarır.'),('olcum','Ölçüm Uzmanı kaç saat gittiğini hesaplar.'),('mimar','Çözüm Mimarı en sade kurguyu tasarlar.'),('belge','Belge Uzmanı şartnameyi veriye çevirir.'),('entegrasyon','Entegrasyon Geliştirici ERP bağlantısını kurar.'),('test','Test Denetçisi gerçek örneklerle sınar.'),('guvenlik','Veri Güvenliği Denetçisi akışı kontrol eder.'),('rapor','Rapor Yazarı sonucu sade dille yazar.'),('kurucu','Buğra kontrol eder, onaylar ve size sunar.')]
SORU=[ # anahtar, soru, kısa cevap, açıklama, [(başlık, metin)]
('ne','Ne?','Tekrar eden işi, kendi kendine yürüyen sisteme çeviriyoruz.','Hazır paket satmıyoruz. İşletmenizin bir sorununu alıyor, ona özel yapay zekâ otomasyonunu kuruyor ve sonucu ölçüyoruz.',[('Ne değiliz?','Yazılım bayisi ya da genel danışmanlık değiliz. ERP’nizi değiştirmenizi istemeyiz.'),('Ne kalır?','Çalışan bir sistem, önce ve sonra ölçümü.')]),
('nerede','Nerede?','İşin yapıldığı yerde: sizin işletmenizde.','İzmir ve çevresinde yerinde çalışıyoruz: Atatürk OSB, Kemalpaşa, Torbalı, Aliağa ve Manisa.',[('Veri nerede?','Bulutta, hibrit ya da tamamen kendi sunucunuzda. Kararı siz verirsiniz.'),('Sistem nerede?','Ekibinizin zaten kullandığı araçların arkasında.')]),
('nezaman','Ne zaman?','İlk rapor ilk dönüşte, ilk çözüm 4–8 haftada.','Keşif iki hafta sürer. Geliştirme, seçilen soruna göre dört ila sekiz hafta alır. Her adımdan sonra devam edip etmemek sizin kararınızdır.',[('Doğru zaman ne?','Aynı işi her hafta elle yapan biri varsa, zamanı gelmiştir.'),('Ne zaman beklemeli?','Süreç her ay kökten değişiyorsa önce onu oturtmak gerekir. Bunu da açıkça söyleriz.')]),
('nasil','Nasıl?','Önce ölçerek, sonra tek bir sorundan başlayarak.','En büyük sürtünmeyi yerinde buluyor, ona özel çözümü kuruyor, kazancı aynı ölçüyle karşılaştırıyoruz. İşe yaradıysa sıradakine geçiyoruz.',[('Hangi araçlarla?','Yapay zekâ modelleri, mevcut ERP’niz, e-postanız ve dosyalarınız.'),('Ekibimiz ne yapar?','Alıştığı araçlarla devam eder. Yeni bir program öğrenmesi gerekmez.')]),
('neden','Neden?','Kayıp çoğu zaman işin içinde değil, iki kişinin arasında.','Bekleyen onay, üç kez girilen veri, aranan dosya. Kimsenin işi olmayan bu boşluklar en pahalı saatleri yer.',[('Neden şimdi?','Belge okuyan ve yazışma hazırlayan modeller artık küçük işletmenin de kullanabileceği maliyette.'),('Neden biz?','Kazancı önce tahmin, sonra gerçekleşen rakamla raporlarız.')]),
('kim','Kim?','Bir kurucu ve on bir yapay zekâ ajanı.','Sizi dinleyen, kararı veren ve sorumluluğu taşıyan kişi Buğra Günay. Araştırma, geliştirme, test ve raporlamada görev alan ajanları o yönetir.',[('Kimin için?','20–250 çalışanlı, kararın hızlı verildiği sanayi işletmeleri için.'),('Kiminle muhatap olurum?','Baştan sona aynı kişiyle.')]),
]
KISA={'satis':'Satış','satinalma':'Satın alma','uretim':'Üretim','kalite':'Kalite','depo':'Depo','disticaret':'Dış ticaret','muhasebe':'Muhasebe','ik':'İK','yonetim':'Yönetim'}
