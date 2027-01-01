"""Uygulamalı rehberler. Metin burada, sayfa build.py içinde üretilir."""
SIPARIS='yeniden-siparis-noktasi.html'
RTARIH=('2027-01-01','1 Ocak 2027')
RTABLO=[('Tedarik süresindeki kullanım','80','120'),('Emniyet stoğu','16','20'),('Yeniden sipariş noktası','96','140')]
RADIM=[('Günlük kullanımı çıkarın.','Son altı ayın stok çıkışlarını gün gün toplayın, ortalamasını alın. Çıkış olmayan günleri sıfır olarak sayın.'),
('Gerçek tedarik süresini bulun.','Her siparişte mal kabul tarihinden sipariş tarihini çıkarın. Süreler çok değişiyorsa ortalama yerine uzun olanları esas alın. Kullanımı iş günüyle hesapladıysanız süreyi de iş günüyle sayın.'),
('Emniyet stoğunu hesaplayın.','1,65 × günlük kullanımın standart sapması × tedarik süresinin karekökü. 1,65 katsayısı yaklaşık yüzde 95 hizmet düzeyine karşılık gelir. Excel’de standart sapma için STDSAPMA.S, karekök için KAREKÖK kullanılır.'),
('Yoldaki siparişi ekleyin.','Karşılaştırmada eldeki stok ile açık siparişi toplayın, müşteriye ayrılmış miktarı düşün. Örnekte elde 90, yolda 60 adet varsa toplam 150’dir. 140’ın üstünde olduğu için yeni sipariş gerekmez.')]
RSSS=[('Asgari stok ile yeniden sipariş noktası aynı şey mi?','Her zaman değil. Asgari stok, ERP’de elle girilen bir sınırdır. Yeniden sipariş noktası kullanım ve tedarik süresinden hesaplanır. Hesaplanan değer asgari stok alanına yazılabilir.'),
('Emniyet stoğuna inince mi sipariş verilir?','Hayır. Sipariş daha önce, yeniden sipariş noktasında verilir. Emniyet stoğu, mal gelene kadar kullanım artarsa diye tutulan paydır.'),
('Ayda birkaç kez kullanılan parçada bu hesap işe yarar mı?','Bu yöntem düzenli kullanılan parçalara uygundur. Seyrek kullanılan parçada sipariş, iş emrindeki ihtiyaca göre verilir.')]
RKAYNAK=[('Supply Chain Management, 8.4 (Pressbooks)','https://pressbooks.pub/supplychainmanagement3005/chapter/8-4-systems-of-how-much-to-order-and-when-to-order/'),
('NC State University, Supply Chain Resource Cooperative','https://scm.ncsu.edu/scm-articles/article/safety-stock-analysis-inventory-management-models-a-tutorial')]
