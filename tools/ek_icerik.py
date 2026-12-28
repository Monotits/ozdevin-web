"""Rakip incelemesinden sonra eklenen bölümler."""
ISTER=['İşi her gün yapan kişilerle kısa görüşmeler','Birkaç gerçek evrak örneği: teklif, fatura, irsaliye, form','ERP’den ya da Excel’den alınmış geçmiş kayıtlar','Sonuçları birlikte değerlendirecek, karar yetkisi olan bir kişi']
KALIR=['İşin gerçekte izlediği yolu gösteren süreç haritası','En çok saat ve hata üreten noktalar, ölçümüyle','Geçmiş kayıtlarda görülen düzenler ve dayandığı kayıtlar','Beklenen kazanca göre sıralanmış iş listesi']
GEREKMEZ=[('Belge zaten veri olarak geliyorsa','E-faturanın içeriği sisteme doğrudan aktarılabilir, okutmaya gerek yoktur.'),
('Kural hep aynıysa','“Stok şu sayının altına inince haber ver” işi basit bir uyarıyla çözülür.'),
('İş ayda birkaç kez yapılıyorsa','Kurulum masrafı kazancı aşabilir.'),
('Geçmiş kayıt azsa','Birkaç aylık veriden güvenilir bir düzen çıkmayabilir. Önce kaydı düzene sokmak gerekir.'),
('Belge okunmuyorsa','Silik tarama ve el yazısında hata artar, insan kontrolü şarttır.')]
DOKUN=[('Keşifte yalnızca okuruz','ERP ve Excel kayıtlarınızda hiçbir şeyi değiştirmeyiz.'),
('Yerini baştan konuşuruz','Bulut, hibrit ya da kendi sunucunuz. Karar sizindir.'),
('Buluta giden veriyi maskeleriz','İsim, telefon ve kimlik bilgisi gönderilmeden önce gizlenir.'),
('Canlı sisteme onaysız yazmayız','Taslak hazırlanır, onaydan sonra işlenir.'),
('Emin olunmayan alan boş kalır','Sistem o alanı doldurmaz, ekibinize sorar.'),
('Aktarılan kaydın izi kalır','Neyin ne zaman işlendiğine sonradan bakılabilir.')]
FIYAT=[('Bağlanacak sistem sayısı','Tek bir ERP’ye bağlanmak ile ERP, e-posta ve depo programını birlikte bağlamak aynı iş yükü değildir.'),
('Belge çeşidi','On tedarikçinin on ayrı fatura düzeni daha çok deneme ister.'),
('Verinin düzeni','Eksik ve çift kayıtlar önce ayıklanır.'),
('Kurulum yeri','Kendi sunucunuzda çalışacaksa donanım gerekebilir.')]
# Tek işin yolculuğu: başlık, [(adım, açıklama)], soru adımı (sıra)
YOL={
'makine':('Bir teklif talebi nasıl ilerler?',[('Talep gelir','E-postada teknik resim ve şartname var.'),('Sistem okur','Malzeme, ölçü ve adedi tabloya çıkarır.'),('Eski işler bulunur','Benzer parçalar eski fiyatlarıyla yan yana gelir.'),('Soru sorulur','“Tolerans okunamadı. Hangisi?”'),('Taslak hazır','Fiyatı ve gönderimi satış sorumlusu onaylar.')]),
'gida':('Bir partinin ihracat evrakı nasıl hazırlanır?',[('Sipariş kesinleşir','Parti, ürün ve alıcı ülke bellidir.'),('Belge listesi çıkar','Ülkeye göre gereken evrak sıralanır.'),('Taslaklar üretilir','Fatura ve çeki listesi tek kayıttan dolar.'),('Soru sorulur','“Etikette 480, listede 490 koli. Hangisi?”'),('Dosya hazır','Son kontrolü ve onayı dış ticaret sorumlusu yapar.')]),
'lojistik':('Bir yükün belgeleri beyana nasıl dönüşür?',[('Belgeler gelir','Fatura, çeki listesi ve konşimento ayrı eklerde.'),('Sistem okur','Alanları ayırır, tek tabloda birleştirir.'),('Farklar işaretlenir','Kilo, kap ve tutar belgeler arasında karşılaştırılır.'),('Soru sorulur','“Kap sayısı iki belgede farklı. Hangisi?”'),('Taslak hazır','Beyanı gümrük müşaviri kontrol eder ve onaylar.')]),
'tekstil':('Atölyeden gelen mesaj kayda nasıl geçer?',[('Mesaj gelir','“2041’den 300 çıktı, 12 hatalı.”'),('Sistem okur','Model, adet ve hata sayısını ayırır.'),('Planla karşılaştırır','Kalan adet ve termin yan yana gelir.'),('Soru sorulur','“2041’in iki rengi var. Hangisi?”'),('Kayıt işlenir','Geciken model sabah özetinde öne çıkar.')]),
}
