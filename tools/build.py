#!/usr/bin/env python3
"""Sayfaları üretir: python3 tools/build.py"""
import json,os,re,datetime
from html import escape as E
T=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(T)
import sys;sys.path.insert(0,T);sys.dont_write_bytecode=True
from icerik import *
V='10';U='https://ozdevin.com.tr/'
LOGO=open(T+'/logo-menu.svg').read().strip();ORG=json.load(open(T+'/org.json'));SSS=json.load(open(T+'/sss.json'))
NAV=[('hizmetler.html','Hizmetler'),('departmanlar.html','Departmanlar'),('5n1k.html','5N1K'),('ekip.html','Ekip'),('ozdevin.html','Özdevin ne demek?')]
def ld(o):return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False).replace('</','<\\/')+'</script>'
def sayfa(dosya,baslik,ozet,govde,ek='',kapanis=True):
    url=U+('' if dosya=='index.html' else dosya)
    nav=''.join(f'<a href="{h}"{" aria-current=page" if h==dosya else ""}>{E(t)}</a>' for h,t in NAV)
    k='' if not kapanis else '<section class="kapanis"><div class="wrap"><div><h2>İlk görüşme ücretsiz, bir saat sürer.</h2><p>Dönüşümüzde firmanıza özel sektör analiz raporunu da gönderiyoruz.</p></div><a class="btn" href="iletisim.html" data-goatcounter-click="cta-kapanis">Analiz isteyin</a></div></section>'
    crumbs='' if dosya=='index.html' else ld({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Ana sayfa","item":U},{"@type":"ListItem","position":2,"name":baslik.split(' · ')[0],"item":url}]})
    h=f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="msvalidate.01" content="2198C00C2704089590C2AE18241CBE8F">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(baslik)}</title>
<meta name="description" content="{E(ozet)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#0f1f45">
<meta property="og:type" content="website"><meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="Özdevin">
<meta property="og:title" content="{E(baslik)}"><meta property="og:description" content="{E(ozet)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{U}img/og.png?v=4"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="favicon.svg?v=4"><link rel="apple-touch-icon" href="img/apple-touch-icon.png?v=4">
<link rel="alternate" type="text/plain" title="LLM özeti" href="llms.txt">
<link rel="preload" href="fonts/figtree-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/outfit-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/site.css?v={V}">
{ek}{crumbs}
</head>
<body>
<header><div class="wrap">
<a class="logo" href="./" aria-label="Özdevin ana sayfa">{LOGO}</a>
<button class="menu" type="button" aria-expanded="false" aria-controls="menu">Menü</button>
<nav id="menu">{nav}<a class="btn" href="iletisim.html" data-goatcounter-click="cta-nav">Analiz isteyin</a></nav>
</div></header>
<main id="top">
{govde}
{k}
</main>
<footer><div class="wrap"><span>© <span id="y">2026</span> Özdevin · İzmir</span><nav aria-label="Alt menü">{nav}<a href="iletisim.html">İletişim</a></nav></div></footer>
<script>window.OZV='{V}'</script>
<script src="js/site.js?v={V}"></script>
<script data-goatcounter="https://ozdevin.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body>
</html>
'''
    open(f'{R}/{dosya}','w').write(h)
def harita(link=False):
    et=''.join((f'<a class="et" data-dept="{d[0]}" href="departmanlar.html#{d[0]}" aria-label="{E(d[1])}"><span class="u">{E(d[1])}</span><span class="k">{KISA[d[0]]}</span></a>' if link else f'<button type="button" class="et" data-dept="{d[0]}" aria-pressed="false" aria-label="{E(d[1])}"><span class="u">{E(d[1])}</span><span class="k">{KISA[d[0]]}</span></button>') for d in DEPT)
    return f'<div class="harita"><canvas aria-hidden="true"></canvas>{et}</div>'
ANAHTAR='<div class="durum"><div class="anahtar" role="group" aria-label="Akış görünümü"><button type="button" data-mod="bugun" aria-pressed="true">Bugün</button><button type="button" data-mod="ozdevin" aria-pressed="false">Özdevin ile</button></div><p aria-live="polite"></p></div>'
li=lambda x:''.join(f'<li>{E(i)}</li>' for i in x)

vsvg='''<svg viewBox="0 0 520 330" role="img" aria-label="Verinin şirket içinde ve bulutta izlediği yol"><rect x="24" y="120" width="306" height="186" rx="16" fill="none" stroke="#7fa0d6" stroke-width="2" stroke-dasharray="7 7"/><text x="42" y="148" fill="#c9d6ee" font-family="Figtree,sans-serif" font-size="15" font-weight="600">Şirketiniz</text>
<g><rect x="84" y="186" width="68" height="56" rx="8" fill="#f1f5fb"/><path d="M98 202h40M98 214h40M98 226h26" stroke="#0f1f45" stroke-width="4" stroke-linecap="round"/><text x="118" y="268" text-anchor="middle" fill="#fff" font-family="Figtree,sans-serif" font-size="14">Veriniz</text></g>
<g class="sunucu"><rect x="204" y="180" width="64" height="20" rx="5" fill="#f1f5fb"/><rect x="204" y="204" width="64" height="20" rx="5" fill="#f1f5fb"/><rect x="204" y="228" width="64" height="20" rx="5" fill="#f1f5fb"/><circle cx="216" cy="190" r="4" fill="#0b766f"/><circle cx="216" cy="214" r="4" fill="#0b766f"/><circle cx="216" cy="238" r="4" fill="#0b766f"/><text x="236" y="272" text-anchor="middle" fill="#fff" font-family="Figtree,sans-serif" font-size="14">Yerel model</text></g>
<g class="bulut"><path d="M388 122a26 26 0 0 1 2-52 38 38 0 0 1 72-6 29 29 0 0 1 4 58z" fill="#f1f5fb"/><text x="428" y="148" text-anchor="middle" fill="#fff" font-family="Figtree,sans-serif" font-size="14">Bulut modeli</text></g>'''+''.join(f'<rect class="vp {k}" x="-9" y="-6" width="18" height="12" rx="3" fill="#2cc5bd"/>' for k in ('i','i','i','d','d','d'))+'</svg>'

# ---------------- ana sayfa
adim=[('Sektör analiz raporu','İlk başvurunuzda, görüşmeden önce firmanıza göre hazırlanmış raporu gönderiyoruz.','Ücretsiz · ilk dönüşte'),('En büyük sürtünmeyi bulmak','Ekiplerinizle yerinde çalışıp en çok saat kaybettiren tek noktayı rakamla tespit ediyoruz.','Sabit fiyat · 2 hafta'),('Geliştirme ve ölçüm','O noktaya özel çözümü kuruyor, önceki ve sonraki durumu aynı ölçüyle karşılaştırıyoruz.','Proje · 4–8 hafta'),('İşe yaradıysa sıradaki','Kazanç rakamla görüldüyse şirketteki bir sonraki soruna geçiyoruz.','Aylık · adım adım')]
steps=''.join(f'<div class="card step{" main" if i==1 else ""}"><h3>{E(a)}</h3><p>{E(b)}</p><span class="tag">{E(c)}</span></div>' for i,(a,b,c) in enumerate(adim))
sayfa('index.html','Özdevin · Yapay Zekâ ve Otomasyon · İzmir','Özdevin, İzmir ve çevresindeki sanayi işletmelerinde zaman kaybettiren süreçleri yerinde inceler, yapay zekâ ile otomatikleştirir ve sonucu ölçerek raporlar.',f'''
<section class="hero iki" data-harita="giris"><div class="wrap">
<div><h1>Ekibinizin zamanını yiyen işleri yerinde buluyor, yapay zekâyla çözüyoruz.</h1>
<p class="lead">İşler departmanların arasında bekler. Biz en çok bekleten noktayı buluyor, oraya özel çözümü kuruyor ve kazancı ölçüyoruz.</p>
<div class="cta"><a class="btn" href="iletisim.html" data-goatcounter-click="cta-hero-analiz">Ücretsiz sektör analizi isteyin</a><a class="btn ghost" href="hizmetler.html">Hizmetlerimiz</a></div></div>
<div>{harita(True)}{ANAHTAR}</div>
</div></section>
<section id="yontem"><div class="wrap"><div class="head"><h2>Önce en büyük sürtünme. Sonra sıradaki.</h2><p>Bir sorunu çözüyor, kazancı ölçüyor, işe yaradığını birlikte gördükten sonra bir sonrakine geçiyoruz. Devam edip etmemek her adımda sizin kararınız.</p></div>
<div class="grid g4 steps">{steps}</div><a class="ok" href="hizmetler.html">Hizmetlerin ayrıntısı →</a></div></section>
<section class="dark" id="veri"><div class="wrap veri-ozet v-hibrit"><div class="head" style="margin-bottom:0"><h2>Verinizin nerede işleneceğine siz karar verirsiniz.</h2><p>Bulut, hibrit ya da tamamen kendi sunucunuzda. Hangi işin yerel modelde ne kadar doğru çalıştığını kurulumdan önce sizin verinizle test ederiz.</p><a class="ok" href="hizmetler.html#veri">Üç seçeneği karşılaştırın →</a></div>{vsvg}</div></section>
<section id="ekip"><div class="wrap"><div class="report"><div><h2>Bir kurucu, on bir yapay zekâ ajanı.</h2><p>Sürecinizi yerinde dinleyen de sistemi kuran da Buğra Günay. Araştırma, geliştirme, test ve raporlamada görev alan ajanları o yönetiyor, son onayı o veriyor.</p><a class="ok" href="ekip.html">Ekibi tanıyın →</a></div>
<div class="sheet"><div class="row"><b>Keşif</b><span>süreç, sektör, ölçüm</span></div><div class="row"><b>Geliştirme</b><span>tasarım, bağlantı, belge</span></div><div class="row"><b>Güvence</b><span>test, veri güvenliği</span></div><div class="row"><b>Takip</b><span>izleme, raporlama</span></div></div></div></div></section>
''',ld(ORG))

# ---------------- hizmetler
hz=''.join(f'<article class="hizmet" id="{i}"><div><h2>{E(a)}</h2><span class="sure">{E(s)}</span></div><div><p>{E(g)}</p><ul class="liste">{li(y)}</ul><p class="cikti"><b>Elinize geçen:</b> {E(c)}</p></div></article>' for i,a,s,g,y,c in HIZMET)
cz=''.join(f'<div><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a,b in COZUM)
va=''.join(f'<article data-id="{i}"><h3>{E(b)}</h3><p>{E(p)}</p><ul class="liste">{li(l)}</ul></article>' for i,a,b,p,l in VERI)
vb=''.join(f'<button type="button" data-v="{i}" aria-pressed="false">{E(a)}</button>' for i,a,*_ in VERI)
sayfa('hizmetler.html','Hizmetler · Özdevin','Ücretsiz sektör analizi, iki haftalık süreç keşfi, yapay zekâ otomasyonu geliştirme ve aylık izleme. Bulut, hibrit veya tamamen yerel kurulum.',f'''
<section class="sayfa"><div class="wrap"><h1>Raporla başlar, ölçülmüş kazançla sürer.</h1><p>Dört hizmet birbirini izler. Her birinin sonunda elinizde somut bir şey kalır, devam kararı sizindir.</p></div></section>
<section><div class="wrap">{hz}</div></section>
<section class="sik"><div class="wrap"><div class="head"><h2>Neler kuruyoruz?</h2><p>Hazır paket değil, işletmenize göre birleştirdiğimiz parçalar.</p></div><div class="cozum">{cz}</div></div></section>
<section class="dark" id="veri"><div class="wrap"><div class="head"><h2>Veriniz nereye kadar gider?</h2><p>Her iş aynı hassasiyette değil. İşin hassasiyetine göre üç kurulumdan birini öneriyoruz.</p></div><div class="veri v-hibrit">{vsvg}<div><div class="anahtar" role="group" aria-label="Kurulum seçeneği">{vb}</div>{va}</div></div></div></section>
''',ld({"@context":"https://schema.org","@type":"ItemList","itemListElement":[{"@type":"ListItem","position":n+1,"item":{"@type":"Service","name":h[1],"description":h[3],"provider":{"@id":U+"#org"},"areaServed":"İzmir","url":U+"hizmetler.html#"+h[0]}} for n,h in enumerate(HIZMET)]}))

# ---------------- departmanlar
pan=''.join(f'<article data-id="{i}"><h2>{E(a)}</h2><p class="cumle">{E(c)}</p><h3>Nerede takılıyor?</h3><dl>{"".join(f"<dt>{E(x)}</dt><dd>{E(y)}</dd>" for x,y in s)}</dl><h3>Ne kurulabilir?</h3><ul>{li(z)}</ul><p class="olcu"><b>Neyi ölçeriz:</b> {E(o)}</p></article>' for i,a,c,s,z,o in DEPT)
ad={d[0]:d[1] for d in DEPT}
cip='<button type="button" aria-pressed="true">Hepsinde ortak</button>'+''.join(f'<button type="button" aria-pressed="false" data-odak="{",".join(o)}" data-neden="{E(n+" Önce şuralara bakarız: "+", ".join(ad[k] for k in o)+".")}">{E(a)}</button>' for i,a,o,n in SEKTOR)
sayfa('departmanlar.html','Departmanlar ve sorunları · Özdevin','Sanayi işletmelerinin ortak dokuz departmanı, her birinin sık yaşadığı süreç sorunları ve kurulabilecek yapay zekâ çözümleri. Etkileşimli 3D harita.',f'''
<section class="sayfa" style="padding:44px 0 24px"><div class="wrap"><h1>Sektör değişir, departmanlar aynı kalır.</h1><p>Odaklandığımız dört sektörün ortak haritası. Bir departmana dokunun, nerede takıldığını görün.</p></div></section>
<section class="kesif" data-harita="tam"><div class="wrap"><div><div class="cipler" role="group" aria-label="Sektör">{cip}</div><p class="neden" aria-live="polite">Bu dokuz birim, dört sektördeki işletmelerin ortak kümesi. Sektör seçin, önce nereye baktığımızı görün.</p>{harita()}{ANAHTAR}</div><div class="panel">{pan}</div></div></section>
''')

# ---------------- 5N1K
yz=''.join(f'<button type="button" data-i="{n}" aria-pressed="false">{E(q[1])}</button>' for n,q in enumerate(SORU))
cv=''.join(f'<article data-id="{i}"><h2>{E(q)}</h2><p class="kisa">{E(k)}</p><p>{E(a)}</p><dl>{"".join(f"<div><dt>{E(x)}</dt><dd>{E(y)}</dd></div>" for x,y in d)}</dl></article>' for i,q,k,a,d in SORU)
sq=''.join(f'<details class="card"><summary>{E(a)}</summary><p>{E(b)}</p></details>' for a,b in SSS)
sayfa('5n1k.html','5N1K: Ne, nerede, ne zaman, nasıl, neden, kim? · Özdevin','Özdevin ne yapar, nerede çalışır, ne kadar sürer, nasıl ilerler, neden gerekir, kim yapar? Altı soruda kısa cevaplar ve sık sorulan sorular.',f'''
<section class="sayfa" style="padding-bottom:20px"><div class="wrap"><h1>Altı soruda Özdevin</h1></div></section>
<section class="dark" style="padding:8px 0 80px"><div class="wrap"><div class="cipler" role="group" aria-label="Sorular">{yz}</div><div class="kup-alan"><div class="sahne2"><div class="kup">{yz.replace("<button ","<button tabindex=-1 ")}</div></div><div class="cevap" aria-live="polite">{cv}</div></div></div></section>
<section id="sss"><div class="wrap"><div class="head"><h2>Sık sorulan sorular</h2></div><div class="faq">{sq}</div></div></section>
''',ld({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in SSS]}))

# ---------------- ekip
IK={'koordinator':'M16 27h12M22 21v12','surec':'M15 31c5 0 4-9 14-8M15 31l0 0','sektor':'M26 30l4 4M16 25a5.500 5.500 0 1 0 11 0a5.500 5.500 0 1 0-11 0','olcum':'M16 33v-5M22 33v-11M28 33v-8','mimar':'M15 33l7-13 7 13M18 28h8','entegrasyon':'M14 27h6M24 27h6M20 23v8M24 23v8','belge':'M17 21h10M17 27h10M17 33h6','test':'M15 27l5 5 9-10','guvenlik':'M22 20l7 3v4c0 4-3 6-7 8-4-2-7-4-7-8v-4z','nobet':'M14 27c4-6 12-6 16 0-4 6-12 6-16 0M22 27h.01','rapor':'M16 33l2-5 9-9 3 3-9 9z'}
def av(i):return f'<svg viewBox="0 0 44 52" aria-hidden="true"><g style="stroke:var(--n,#2cc5bd);fill:var(--n,#2cc5bd)"><path d="M13 5h18" stroke-width="2.400"/><circle cx="13" cy="5" r="3.600" stroke="none"/><circle cx="31" cy="5" r="3.600" stroke="none"/></g><circle cx="22" cy="31" r="17" fill="none" style="stroke:var(--h,#fff)" stroke-width="4.500"/><path d="{IK[i]}" transform="translate(0 4)" fill="none" style="stroke:var(--n,#7fe6e0)" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def dg(a,c=''):return f'<button type="button" class="dugum {c}" data-id="{a[0]}" aria-pressed="false">{av(a[0])}<span><b>{E(a[2])}</b><small>Yapay zekâ ajanı</small></span></button>'
bir=''.join(f'<div class="birim"><h2>{b}</h2>{"".join(dg(a) for a in AJAN if a[1]==b)}</div>' for b in ('Keşif','Geliştirme','Güvence','Takip'))
def dt(a):return f'<article data-id="{a[0]}"><div><h2>{E(a[2])}</h2><p class="cumle" style="margin-bottom:0">{E(a[3])}</p><span class="rozet">Yapay zekâ ajanı{" · "+a[1] if a[1] else ""}</span></div><div><h3 style="margin-top:0">Yetkinlikler</h3><ul>{li(a[4])}</ul><dl class="olcu"><dt>Alır</dt><dd>{E(a[5])}</dd><dt>Verir</dt><dd>{E(a[6])}</dd><dt>Sınırı</dt><dd>{E(a[7])}</dd></dl></div></article>'
A='https://apps.apple.com/us/developer/bugra-gunay/id1540057343';P='https://play.google.com/store/apps/details?id=com.ikimizinnotu.app'
def dl(u,t,g):return f'<a href="{u}" target="_blank" rel="noopener" data-goatcounter-click="{g}">{t}</a>'
kur=f'''<article data-id="kurucu" class="person" style="display:grid"><div><h2>Buğra Günay</h2><p class="role">Kurucu · Süreç analizi ve otomasyon</p><p class="lead2">11 yıl rapor denetledi. Şimdi sürecinizi ölçüyor.</p><a class="li" data-goatcounter-click="linkedin-bugra" href="https://www.linkedin.com/in/bgunay/" target="_blank" rel="noopener">LinkedIn →</a></div><div style="color:var(--ink-2)"><p>Lisanslı gayrimenkul değerleme uzmanı ve denetçi olarak imza attığı 3.500'den fazla değerleme raporunda sorduğu soru aynıydı: <em>Bu sonucun kanıtı var mı?</em> İşletmenizde de aynı soruyla başlar.</p><p>2019'dan beri kendi yazılım ürünlerini kuruyor: {dl(A,"App Store","link-appstore")} ve {dl(P,"Google Play","link-googleplay")}'de yayında olan mobil uygulamalar, toplumsal stres endeksi {dl("https://thehumanindex.org","The Human Index","link-humanindex")} ve yakın mesai arkadaşlarıyla geliştirdiği İK analitiği platformu {dl("https://normsignal.com","NormSignal","link-normsignal")}. Uygulamalarının tanıtım içeriklerini kendi kurduğu yapay zekâ destekli otomasyon sistemiyle üretiyor ve otomatik olarak yayınlıyor. Size önerdiği yöntemi önce kendi işinde denedi.</p></div></article>'''
sayfa('ekip.html','Ekip: bir kurucu, on bir yapay zekâ ajanı · Özdevin','Özdevin ekibi: kurucu Buğra Günay ve keşif, geliştirme, güvence ve takip birimlerinde görev alan on bir yapay zekâ ajanı. Görevleri, yetkinlikleri ve sınırları.',f'''
<section class="sayfa" style="padding-bottom:36px"><div class="wrap"><h1>Bir kurucu, on bir yapay zekâ ajanı</h1><p>Kararı ve sorumluluğu bir insan taşır. Tekrar eden işi ajanlar yapar. Size önerdiğimiz düzenin kendisiyiz.</p></div></section>
<section class="ekip"><div class="wrap">
<div class="devir"><button type="button" class="btn" id="oynat">Akışı oynat</button><p aria-live="polite">Bir teklif otomasyonu talebi ekipte nasıl dolaşır?</p></div>
<div class="sema"><button type="button" class="dugum kurucu" data-id="kurucu" aria-pressed="true"><img src="img/bugra-gunay.jpg" alt="" width="64" height="64"><span><b>Buğra Günay</b><small>Kurucu · hedef, karar, onay</small></span></button><div class="hat"></div>{dg(AJAN[0],"ust")}<div class="hat"></div><div class="birimler">{bir}</div></div>
<div class="panel ajan-detay">{kur}{"".join(dt(a) for a in AJAN)}</div>
</div></section>
<section><div class="wrap"><div class="head" style="margin-bottom:0"><h2>Ajanlar neyi yapmaz?</h2><p>Müşteriye tek başına söz vermez, onaysız canlı sisteme dokunmaz, emin olmadığı yeri insana sorar.</p></div></div></section>
<script type="application/json" id="akis">{json.dumps(AKIS,ensure_ascii=False)}</script>
''',ld({"@context":"https://schema.org","@type":"AboutPage","name":"Özdevin ekibi","url":U+"ekip.html","about":{"@id":U+"#org"}}))

# ---------------- özdevin (isim)
ilk=[('Hazır paket yok','Her çözüm işletmeye, sektöre ve soruna göre tasarlanır.'),('Ölçmeden vaat yok','Kazancı önce tahmin, sonra gerçekleşen rakamla raporlarız.'),('Kişiyi değil süreci ölçeriz','Amaç çalışanı izlemek değil, işin önündeki engeli kaldırmak.'),('Alışkanlığı bozmayız','Ekibiniz kullandığı araçlarla devam eder, sistem arka planda çalışır.')]
sayfa('ozdevin.html','Özdevin ne demek? · Özdevin','Özdevin adı “öz” (kendi) ve “devinmek” (hareket etmek) sözcüklerinden gelir: kendi kendine hareket eden. İsmin, logonun ve ilkelerimizin hikâyesi.',f'''
<section class="isim"><div class="wrap"><div><h1>Özdevin: kendi kendine hareket eden</h1><p>Bir işin, başında biri durmadan yürümesi. Yaptığımız işin en kısa tarifi bu, o yüzden adımız da bu.</p></div><div class="simge"><canvas role="img" aria-label="Dönen Ö simgesi: halkanın içinde bir top kendi kendine dönüyor"></canvas></div></div></section>
<section><div class="wrap"><div class="hece"><div><b>öz</b><span>Kendi. Özgüven, özveri ve özçekimdeki “öz”.</span></div><i>+</i><div><b>devin</b><span>Devinmek: hareket etmek. Devinim: hareket.</span></div><i>=</i><div><b>özdevin</b><span>Kendi kendine devinen. Akrabası “özdevinim”, otomasyonun Türkçe karşılığıdır.</span></div></div></div></section>
<section class="sik"><div class="wrap"><div class="duz"><div class="head" style="margin-bottom:20px"><h2>Neden bu isim?</h2></div><p>“Otomasyon” deyince akla robot kollar geliyor. Oysa bir işletmede en çok zamanı, kimsenin fark etmediği küçük işler alıyor: aranan dosya, hatırlatılan onay, üçüncü kez girilen fatura.</p><p>Bu işlerin durduğu yerden kendi kendine ilerlemesini istiyoruz. Türkçe, söylenişi kolay ve anlamı doğrudan işe bakan bir kelime aradık. Özdevin’i bulduk.</p></div></div></section>
<section class="sik" id="logo"><div class="wrap"><div class="report"><img src="img/logo.svg?v=4" alt="Özdevin logosu" style="width:100%;max-width:360px;height:auto;margin:auto"><div><h2>Logo ne anlatıyor?</h2><p><b>Halka işletmenizdir.</b> Her şey bu sınırın içinde olur, veriniz isterseniz dışarı çıkmaz.</p><p style="margin-top:12px"><b>İki nokta departmanlardır.</b> İş çoğu zaman ikisinin arasında bekler.</p><p style="margin-top:12px"><b>Çizgi bizim işimizdir.</b> İki nokta bağlanınca iş kendi kendine yürür.</p></div></div></div></section>
<section class="dark"><div class="wrap"><div class="head"><h2>Hayal satmıyoruz.</h2></div><div class="ilke">{"".join(f"<div><h3>{E(a)}</h3><p>{E(b)}</p></div>" for a,b in ilk)}</div></div></section>
''')

# ---------------- iletişim
opt=''.join(f'<option>{E(s[1])}</option>' for s in SEKTOR)
sayfa('iletisim.html','İletişim · Özdevin','Ücretsiz ilk görüşme ve firmanıza özel sektör analiz raporu için Özdevin’e yazın. İzmir ve çevresi. info@ozdevin.com.tr',f'''
<section class="sayfa"><div class="wrap"><h1>En çok vakit kaybettiren işi anlatın.</h1><p>İlk dönüşümüzde firmanıza özel sektör analiz raporunu da gönderiyoruz. İlk görüşme ücretsiz, bir saat sürer.</p></div></section>
<section><div class="wrap"><div class="card contact" style="padding:clamp(22px,4vw,40px)"><div><dl>
<div><dt>E-posta</dt><dd><a href="mailto:info@ozdevin.com.tr">info@ozdevin.com.tr</a></dd></div>
<div><dt>Telefon</dt><dd id="tel"><button type="button" class="revealbtn" id="telbtn" data-goatcounter-click="telefon-goster">Numarayı göster</button></dd></div>
<div><dt>Bölge</dt><dd>İzmir ve çevresi</dd></div></dl></div>
<form id="f" novalidate><label>Adınız soyadınız<input name="ad" required autocomplete="name"></label><label>Firma<input name="firma" required autocomplete="organization"></label><label>Sektör<select name="sektor">{opt}<option>Diğer</option></select></label><label>Telefon veya e-posta<input name="iletisim" required></label><label>En çok vakit kaybettiren iş<textarea name="mesaj" placeholder="Örn. teklif hazırlamak üç gün sürüyor"></textarea></label><p id="uyari" role="alert" style="color:#a3260f;font-size:15px"></p><button class="btn" type="submit">Analiz isteyin</button><p class="small">Butona bastığınızda e-posta uygulamanız mesaj hazır olarak açılır.</p></form></div></div></section>
''',ld({"@context":"https://schema.org","@type":"ContactPage","url":U+"iletisim.html","about":{"@id":U+"#org"}}),kapanis=False)

# eski adres
open(R+'/logo.html','w').write(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><title>Özdevin ne demek?</title><link rel="canonical" href="{U}ozdevin.html"><meta http-equiv="refresh" content="0;url=ozdevin.html#logo"></head><body><a href="ozdevin.html#logo">Bu sayfa taşındı</a></body></html>\n')
bugun=datetime.date.today().isoformat()
open(R+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{U}{p}</loc><lastmod>{bugun}</lastmod></url>\n' for p in ['']+[h for h,_ in NAV]+['iletisim.html'])+'</urlset>\n')
l=open(R+'/llms.txt').read();i=l.index('## Sayfalar');j=l.index('## İletişim')
open(R+'/llms.txt','w').write(l[:i]+f'''## Sayfalar
- [Ana sayfa]({U}): Yöntem özeti ve şirket haritası.
- [Hizmetler]({U}hizmetler.html): Dört hizmet, kurulan çözümler, bulut / hibrit / yerel veri seçenekleri.
- [Departmanlar]({U}departmanlar.html): Dokuz ortak departman, sık yaşanan sorunlar, kurulabilecek çözümler, sektöre göre öncelikler.
- [5N1K]({U}5n1k.html): Altı soruda Özdevin ve sık sorulan sorular.
- [Ekip]({U}ekip.html): Kurucu Buğra Günay ve on bir yapay zekâ ajanının görevleri, yetkinlikleri, sınırları.
- [Özdevin ne demek?]({U}ozdevin.html): İsmin ve logonun anlamı, ilkeler.
- [İletişim]({U}iletisim.html)

'''+l[j:])
print('tamam')
