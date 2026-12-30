"""KOBİ'ler için yapay zekâ ve dijital dönüşüm destekleri (yalnızca Türkiye).
Yeni destek = DESTEK listesine bir kayıt. Tutar, oran ve şart kurumun kendi sayfasından okunur, DKONTROL güncellenir."""
DSAYFA='kobi-yapay-zeka-destekleri.html'
DKONTROL=('2026-12-30','30 Aralık 2026')
# id, ad, kurum, durum (acik|kapali|bekle), durum metni, öne çıkan rakam, rakam açıklaması, kime, ne karşılar[], nasıl başvurulur, bağlantı
DESTEK=[
('yonde','YÖNDE: Yönderlik ve Değerlendirme Destek Programı','KOSGEB','acik','Başvuru açık','%100','geri ödemesiz','KOSGEB’e kayıtlı, işletme beyanı güncel işletmeler',
 ['Dijital dönüşüm analizi ve yol haritası: hizmet başına 20.000 TL, toplam 40.000 TL','Yalın olgunluk analizi: toplam 40.000 TL','Sürdürülebilirlik raporlaması: toplam 200.000 TL','Programın toplam üst sınırı 700.000 TL'],
 'KOSGEB sisteminden başvurulur. Dijital dönüşüm analizini TÜBİTAK TÜSSİDE’nin yetkilendirdiği danışmanlar yapar.','https://www.kosgeb.gov.tr/site/tr/genel/destekdetay/9165/yonde-yonderlik-ve-degerlendirme-destek-programi'),
('dijital-donusum','KOBİ Dijital Dönüşüm Destek Programı','KOSGEB','acik','Başvuru açık','20 puan','kredi faizine destek','İmalat sektöründeki küçük ve orta ölçekli işletmeler. Son yıl öz kaynakları, son üç yılın en az birinde de faaliyet kârı pozitif olmalı',
 ['Makine, teçhizat, donanım ve yazılım giderleri için 1 ile 20 milyon TL arası banka kredisi','Kredinin faizine geri ödemesiz 20 puan destek','36 aya kadar vade, banka uygun bulursa 6 aya kadar ödemesiz dönem'],
 'Önce yetkili bir danışmandan onaylı dijital olgunluk raporu alınır, ardından e-Devlet üzerinden KOSGEB’e başvurulur. Kredi TEB, İş Bankası ya da Yapı Kredi’den kullanılır.','https://www.kosgeb.gov.tr/site/tr/genel/destekdetay/9144/kobi-dijital-donusum-destek-programi'),
('tubitak-1507','1507 KOBİ Ar-Ge Başlangıç Destek Programı','TÜBİTAK','kapali','Yeni çağrı bekleniyor','%75','hibe','Ar-Ge projesi olan, KOBİ ölçeğindeki sermaye şirketleri',
 ['Bütçesi 3,5 milyon TL’ye kadar olan projeler','Personel, yazılım, donanım ve malzeme giderleri','Danışmanlık ve hizmet alımı giderleri'],
 'Yılda iki kez çağrı açılır. 2026’nın ikinci çağrısı kasımda kapandı, projeyi yeni çağrı açılmadan hazırlamak zaman kazandırır.','https://tubitak.gov.tr/tr/destekler/sanayi/ulusal-destek-programlari/1507-tubitak-kobi-ar-ge-baslangic-destek-programi'),
('tubitak-1711','1711 Yapay Zekâ Ekosistem Çağrısı','TÜBİTAK','kapali','Yeni çağrı bekleniyor','%10','müşteri KOBİ’nin payı','Yapay zekâ çözümüne ihtiyacı olan sermaye şirketleri',
 ['Bütçesi 10 milyon TL’ye, süresi 24 aya kadar olan projeler','Müşteri KOBİ ise teknoloji sağlayıcının giderinin yüzde 10’unu öder, kabul edilen harcamanın yüzde 70’ini TÜBİTAK karşılar'],
 'Müşteri işletme, KOBİ ölçeğinde bir teknoloji sağlayıcı ve bir üniversite ya da kamu araştırma merkeziyle birlikte başvurur. Çağrı yılda bir açılır, sonuncusu 2 Ekim 2026’da kapandı.','https://tubitak.gov.tr/tr/destekler/sanayi/ulusal-destek-programlari/1711-yapay-zeka-ekosistem-cagrisi'),
('kupon','KOBİ Yapay Zekâ Kuponu','Sanayi ve Teknoloji Bakanlığı','bekle','İlk çağrı bekleniyor','1.000','kupon, ilk yıl hedefi','KOBİ’ler ve girişimler',
 ['Yapay Zekâ Eylem Planı, ilk 12 ayda en az 1.000 kupon dağıtılmasını öngörüyor','Tutarı ve şartları çağrıyla birlikte açıklanacak'],
 'Başvuru henüz açılmadı. Çağrı yayımlandığında bu sayfaya ekleyeceğiz.','https://www.sanayi.gov.tr/yapayzekaeylemplani'),
]
YON=[('Nereden başlayacağınızı görmek istiyorsanız','yonde','YÖNDE','Dijital dönüşüm analizi ve yol haritası'),
('Yazılım ve donanım alacaksanız','dijital-donusum','KOBİ Dijital Dönüşüm','Kredi faizine destek'),
('Size özel yeni bir çözüm geliştirecekseniz','tubitak-1507','TÜBİTAK 1507','Ar-Ge projesine hibe'),
('Üniversiteyle ortak bir yapay zekâ projesi düşünüyorsanız','tubitak-1711','TÜBİTAK 1711','Üç ortaklı yapay zekâ projesi')]
DSSS=[('Yapay zekâ projesi için KOSGEB desteği var mı?','Var. İmalat sektöründeki küçük ve orta ölçekli işletmeler, KOBİ Dijital Dönüşüm Destek Programı ile yazılım, donanım ve makine yatırımı için kullandıkları kredinin faizine destek alabilir. YÖNDE programı da dijital dönüşüm analizi ve yol haritası giderini belirlenen sınıra kadar geri ödemesiz karşılar.'),
('Dijital olgunluk raporu nereden alınır?','TÜSSİDE, MEXT ya da İHKİB’in yetkilendirdiği danışmanlardan alınır. Bu rapor, KOSGEB KOBİ Dijital Dönüşüm Destek Programı’na başvurunun ön koşuludur.'),
('Mikro işletmeler bu desteklerden yararlanabilir mi?','KOBİ Dijital Dönüşüm programı mikro işletmeleri kapsamaz. YÖNDE’nin başvuru şartlarında ise işletme büyüklüğü sınırı yer almaz.'),
('Şahıs firması TÜBİTAK 1507’ye başvurabilir mi?','Hayır. 1507, KOBİ ölçeğindeki sermaye şirketlerine (limited, anonim gibi) açıktır.')]
