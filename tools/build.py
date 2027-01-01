#!/usr/bin/env python3
"""Sayfaları üretir: python3 tools/build.py"""
import json,os,re,datetime
from html import escape as E
T=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(T)
import sys;sys.path.insert(0,T);sys.dont_write_bytecode=True
from icerik import *
from sektor_sayfa import *
from ek_icerik import *
from vaka import VAKA
from mevzuat import *
from destek import *
from rehber import *
V='40';U='https://ozdevin.com.tr/'
LOGO=open(T+'/logo-menu.svg').read().strip();ORG=json.load(open(T+'/org.json'));SSS=json.load(open(T+'/sss.json'))
NAV=[('hizmetler.html','Hizmetler'),('departmanlar.html','Sektörler'),('vakalar.html','Vakalar'),('ekip.html','Ekip'),('5n1k.html','Sorular')]
def ld(o):return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False).replace('</','<\\/')+'</script>'
ALT=[(SS[k]['dosya'],n) for k,n in (('makine','Makine ve otomotiv'),('gida','Gıda ve tarım'),('lojistik','Lojistik ve gümrük'),('tekstil','Tekstil ve hazır giyim'))]+[(IZMIR,'İzmir')]
ALTLIK=[('Hizmetler',[('hizmetler.html#'+h[0],h[1]) for h in HIZMET]+[('hizmetler.html','Tüm hizmetler')]),
('Sektörler',ALT[:4]+[('departmanlar.html','Dokuz departman')]),
('Kaynaklar',[('vakalar.html','Vaka incelemeleri'),(DSAYFA,'KOBİ destekleri'),(MEVZUAT,'Yapay zekâ mevzuatı'),(SIPARIS,'Yeniden sipariş noktası'),('5n1k.html','Sık sorulan sorular')]),
('Özdevin',[('ekip.html','Ekip'),('ozdevin.html','Özdevin ne demek?'),(IZMIR,'İzmir’de Özdevin'),('iletisim.html','İletişim'),('https://www.linkedin.com/company/ozdevin/','LinkedIn')])]
def altlik(dosya):
    cur=lambda h:' aria-current="page"' if h==dosya else ''
    s=''.join(f'<nav aria-labelledby="alt{n}"><h2 id="alt{n}">{E(b)}</h2><ul>{"".join(f'<li><a href="{h}"{cur(h)}{' target="_blank" rel="noopener"' if h[:4]=="http" else ""}>{E(t)}</a></li>' for h,t in l)}</ul></nav>' for n,(b,l) in enumerate(ALTLIK))
    return f'''<footer><div class="wrap"><div class="alt-ust"><div class="alt-marka"><a class="logo" href="./" aria-label="Özdevin ana sayfa">{LOGO}</a><p>Tekrar eden işi sisteme, biriken veriyi yol haritasına çeviriyoruz.</p><p class="yer">İzmir ve Manisa’daki sanayi işletmeleri için</p></div>{s}</div><div class="alt-dip"><span>© <span id="y">2026</span> Özdevin</span><a href="kisisel-veriler.html"{cur('kisisel-veriler.html')}>Kişisel verileriniz</a></div></div></footer>'''
def sayfa(dosya,baslik,ozet,govde,ek=''):
    kapanis=BANT.get(dosya) or (('Hangi süreci iyileştirmek istiyorsunuz?','Yazın, firmanıza özel sektör raporunu ilk dönüşümüzde ücretsiz gönderelim.') if dosya in [h for h,_ in ALT] else None)
    url=U+('' if dosya=='index.html' else dosya)
    sek=dosya in [h for h,_ in ALT[:4]]
    nav=''.join(f'<a href="{h}"{" aria-current=page" if h==dosya else " aria-current=true" if sek and h=="departmanlar.html" else ""}>{E(t)}</a>' for h,t in NAV)
    alt=''.join(f'<a href="{h}"{" aria-current=page" if h==dosya else ""}>{E(t)}</a>' for h,t in ALT)
    k='' if not kapanis else f'<section class="kapanis"><div class="wrap"><div><h2>{E(kapanis[0])}</h2><p>{E(kapanis[1])}</p></div><a class="btn" href="iletisim.html" data-goatcounter-click="cta-kapanis">Rapor isteyin</a></div></section>'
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
<nav id="menu">{nav}<a class="btn" href="iletisim.html" data-goatcounter-click="cta-nav">Rapor isteyin</a></nav>
</div></header>
<main id="top">
{govde}
{k}
</main>
{altlik(dosya)}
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
BANT={SIPARIS:('Sipariş noktaları kendiliğinden güncellensin mi?','Yazın, stok ve satın alma kayıtlarınızda nereden başlanacağını sektör raporunuzda gösterelim.'),DSAYFA:('Hangi süreçten başlamalısınız?','Yazın, firmanıza özel sektör raporunu gönderelim. Destek başvurusu için de iyi bir başlangıç noktası olur.'),MEVZUAT:('Yapay zekâyı kuralına uygun kurmak ister misiniz?','Yazın, hangi işin hangi veriyle yapılabileceğini sektör raporunuzda gösterelim.'),'index.html':('Hangi süreci iyileştirmek istiyorsunuz?','Yazın, firmanıza özel sektör raporunu ilk dönüşümüzde ücretsiz gönderelim.'),'vakalar.html':('Benzer bir sorun sizde de var mı?','Yazın, nereden başlanacağını firmanıza özel sektör raporunda gösterelim.'),'hizmetler.html': ('İlk adım ücretsiz: sektör raporu.', 'Yazın, ilk dönüşümüzde gönderelim.'), 'departmanlar.html': ('Hangi süreci iyileştirmek istiyorsunuz?', 'Sürecinizi ya da verinizle ilgili sorunuzu yazın, sektör raporunu ilk dönüşümüzde gönderelim.'), '5n1k.html': ('Burada yanıtını bulamadığınız bir soru mu var?', 'Yazın, yanıtıyla birlikte sektör raporunuzu gönderelim.'), 'ekip.html': ('İlk görüşmeyi kurucu Buğra Günay yapar.', 'Yazın, firmanıza özel sektör raporunu gönderelim. İlk görüşme ücretsizdir ve bir saat sürer.'), 'ozdevin.html': ('Hangi işin kendiliğinden ilerlemesini istersiniz?', 'Sürecinizi ya da verinizle ilgili sorunuzu yazın, firmanıza özel sektör raporunu ilk dönüşümüzde gönderelim.')}
ANAHTAR='<div class="durum"><div class="anahtar" role="group" aria-label="Akış görünümü"><button type="button" data-mod="bugun" aria-pressed="true">Bugün</button><button type="button" data-mod="ozdevin" aria-pressed="false">Özdevin ile</button></div><p aria-live="polite"></p></div>'
li=lambda x:''.join(f'<li>{E(i)}</li>' for i in x)

vsvg='''<svg viewBox="0 0 520 330" role="img" aria-label="Verinin şirket içinde ve bulutta izlediği yol"><rect x="24" y="120" width="306" height="186" rx="16" fill="none" stroke="#7fa0d6" stroke-width="2" stroke-dasharray="7 7"/><text x="42" y="148" fill="#c9d6ee" font-family="Figtree,sans-serif" font-size="15" font-weight="600">Şirketiniz</text>
<g fill="none" stroke="#7fa0d6" stroke-width="2" stroke-linecap="round" stroke-dasharray="1 7"><path class="hat-i" d="M160 204H202M160 226H202"/><path class="hat-d" d="M118 214C118 130 230 96 428 96"/></g><rect class="vp i" x="-9" y="-6" width="18" height="12" rx="3" fill="#2cc5bd"/><rect class="vp i" x="-9" y="-6" width="18" height="12" rx="3" fill="#2cc5bd"/><rect class="vp i" x="-9" y="-6" width="18" height="12" rx="3" fill="#2cc5bd"/><rect class="vp d" x="-9" y="-6" width="18" height="12" rx="3" fill="#2cc5bd"/><rect class="vp d" x="-9" y="-6" width="18" height="12" rx="3" fill="#2cc5bd"/><rect class="vp d" x="-9" y="-6" width="18" height="12" rx="3" fill="#2cc5bd"/>
<g><rect x="84" y="186" width="68" height="56" rx="8" fill="#f1f5fb"/><path d="M98 202h40M98 214h40M98 226h26" stroke="#0f1f45" stroke-width="4" stroke-linecap="round"/><text x="118" y="268" text-anchor="middle" fill="#fff" font-family="Figtree,sans-serif" font-size="14">Veriniz</text></g>
<g class="sunucu"><rect x="204" y="180" width="64" height="20" rx="5" fill="#f1f5fb"/><rect x="204" y="204" width="64" height="20" rx="5" fill="#f1f5fb"/><rect x="204" y="228" width="64" height="20" rx="5" fill="#f1f5fb"/><circle cx="216" cy="190" r="4" fill="#0b766f"/><circle cx="216" cy="214" r="4" fill="#0b766f"/><circle cx="216" cy="238" r="4" fill="#0b766f"/><text x="236" y="272" text-anchor="middle" fill="#fff" font-family="Figtree,sans-serif" font-size="14">Yerel model</text></g>
<g class="bulut"><path d="M388 122a26 26 0 0 1 2-52 38 38 0 0 1 72-6 29 29 0 0 1 4 58z" fill="#f1f5fb"/><text x="428" y="148" text-anchor="middle" fill="#fff" font-family="Figtree,sans-serif" font-size="14">Bulut modeli</text></g></svg>'''

DD={d[0]:d for d in DEPT}
def kartlar(haric=None):
    return '<div class="sk-kart">'+''.join(f'<a class="card" href="{SS[x[0]]["dosya"]}"><h3>{E(x[1])}</h3><p>{E(x[3])}</p><span>Sayfayı açın →</span></a>' for x in SEKTOR if x[0]!=haric)+'</div>'
def faq(q):return '<div class="faq acikf">'+''.join(f'<div class="card"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a,b in q)+'</div>'
def faqld(q):return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in q]}
IMZA=f'<p class="imza">Hazırlayan: <a href="ekip.html#bugra">Buğra Günay</a>, Özdevin kurucusu · <time datetime="{TARIH[0]}">{TARIH[1]}</time></p>'
assert all(set(SD[x[0]])==set(DD) for x in SEKTOR)
def sd(x,k):
    c,p,z,o=SD[x[0]][k];return (k,DD[k][1],c,p,z,o)
def kagit(x):
    dep=[sd(x,k) for k in x[2]]
    harita9="".join(f'<span class="{"o" if d[0] in x[2] else ""}">{KISA[d[0]]}</span>' for d in (DD[k] for k in ("satis","uretim","disticaret","satinalma","yonetim","depo","muhasebe","ik","kalite")))
    return f'''<article class="kagit" data-s="{x[0]}"><span class="damga">Örnek</span><header><b>Sektör raporu</b><span>{E(x[1])}</span></header><p>{E(x[3])}</p><h3>Önce bakılacak üç departman</h3><div class="kg"><div class="h9" aria-hidden="true">{harita9}</div><dl>{"".join(f"<dt>{E(d[1])}</dt><dd>{E(d[2])}</dd>" for d in dep)}</dl></div><div class="iki2"><div><h3>Kurulabilecek</h3><p>{E(dep[0][4][0])}.</p></div><div><h3>Ölçülecek</h3><p>{E(dep[0][5])}</p></div></div><p class="vara"><b>Veride aranacak</b>{E(ORS[x[0]][x[2][0]])}</p><div class="bos"><i></i><i></i><i></i><span>Firmanıza özel bölüm, yazdıklarınıza göre doldurulur.</span></div></article>'''
# Tek kapı: işi yürüt, veride gör, yön ver
_vals=[30,34,28,62,32,29,35,64,31,33,28,61,30]
DG=[('Yürüt','Elle yapılan iş sisteme geçer. Hatalı ya da eksik kayıt ilerlemeden ayrılır.','Daha az yük, daha az hata','<path d="M14 62H266" stroke="#c9d1de" stroke-width="2"/>'+''.join(f'<rect class="akan" style="animation-delay:-{d}s" x="14" y="53" width="26" height="18" rx="4" fill="#2cc5bd"/>' for d in (0,1.5,3,4.5))+'<path d="M140 98v12" stroke="#f2a33a" stroke-width="2" stroke-dasharray="3 3"/><rect class="dus" x="127" y="104" width="26" height="18" rx="4" fill="#f2a33a"/><rect x="128" y="26" width="24" height="72" rx="6" fill="#16295a"/><circle class="goz" cx="140" cy="62" r="5" fill="#2cc5bd"/>'),
('Gör','Bu kayıtta ve yılların ERP verisinde örüntü, yani tekrar eden düzen aranır: hangi gecikme, hangi hata, neyle birlikte geliyor?','Dayandığı kayıtlarla','<path d="M14 112H266" stroke="#c9d1de" stroke-width="2"/>'+''.join(f'<rect x="{18+i*19}" y="{110-h}" width="12" height="{h}" rx="3" fill="{"#2cc5bd" if h>50 else "#c9d1de"}"{f' class="tepe t{i//4}"' if h>50 else ""}/>' for i,h in enumerate(_vals))+'<path class="yay t1" d="M81 36q38-26 76 0" fill="none" stroke="#0b766f" stroke-width="2" stroke-dasharray="4 4"/><path class="yay t2" d="M157 36q38-26 76 0" fill="none" stroke="#0b766f" stroke-width="2" stroke-dasharray="4 4"/>'+''.join(f'<circle class="yay t{n}" cx="{x}" cy="36" r="4" fill="#0b766f"/>' for n,x in enumerate((81,157,233)))+'<rect class="tara" x="13" y="14" width="3" height="102" rx="1.5" fill="#16295a"/>'),
('Yön ver','Görülen, yol haritasına dönüşür. Sıradaki otomasyonu ya da araştırılacak soruyu birlikte seçeriz.','Sıradaki adım, gerekçesiyle','<path d="M20 104H92Q112 104 112 84V80Q112 62 132 62H168Q188 62 188 44V42Q188 26 206 26H250" fill="none" stroke="#c9d1de" stroke-width="8" stroke-linecap="round"/><path class="rota" pathLength="100" d="M20 104H92Q112 104 112 84V80Q112 62 132 62H168Q188 62 188 44V42Q188 26 206 26H250" fill="none" stroke="#2cc5bd" stroke-width="8" stroke-linecap="round"/><circle cx="20" cy="104" r="9" fill="#16295a"/><circle class="son" cx="252" cy="26" r="9" fill="#fff" stroke="#c9d1de" stroke-width="5"/><circle class="isaret" r="11" fill="#fff" stroke="#16295a" stroke-width="6"/>')]
DONGU='<section id="dongu"><div class="wrap"><div class="head"><h2>İş yürürken veri birikir. Veri, sıradaki adımı gösterir.</h2></div><ol class="dg">'+''.join(f'<li><svg viewBox="0 0 280 128" aria-hidden="true">{g}</svg><h3>{a}</h3><p>{b}</p><span>{c}</span></li>' for a,b,c,g in DG)+'</ol><p class="geri"><i aria-hidden="true"></i><b>Yeni adım, yeni kayıt. Döngü buradan başa döner.</b></p><a class="ok" href="hizmetler.html">Hizmetler, süreler ve kapsam →</a></div></section>'
VOZET='<section id="vakalar"><div class="wrap"><div class="head"><h2>Benzer işletmelerde ne yapıldı?</h2><p>Kamuya açık kaynaklardan incelediğimiz uygulamalar.</p></div><div class="vk3">'+''.join(f'<a class="card" href="vakalar.html#{v[0]}"><small>{E(v[2].split(" · ")[0])}</small><b>{E(v[3][0])}</b><span>{E(v[3][1])}</span><h3>{E(v[1])}</h3><em>{E(v[4])}</em></a>' for v in VAKA[:3])+'</div><a class="ok" href="vakalar.html">Tüm incelemeler →</a></div></section>'
ADIM4=[('Ücretsiz','Sektör raporu','Firmanıza özel hazırlanır, ilk görüşmeden önce gönderilir.'),('2 hafta','Keşif','Süreç yerinde ölçülür, beklenen kazanç hesaplanır. Fiyatı sabittir.'),('4–8 hafta','Geliştirme','Çözüm mevcut ERP’nize bağlanır, ekibinizle birlikte devreye alınır.'),('Aylık','İzleme','Kazanç ölçülür, sıradaki adım birlikte seçilir.')]
# ---------------- ana sayfa
sayfa('index.html','Sanayi İşletmeleri İçin Yapay Zekâ ve Otomasyon · Özdevin, İzmir','Özdevin, İzmir ve çevresindeki sanayi işletmelerinde tekrar eden işleri yapay zekâ ile otomatikleştirir, hataları azaltır ve biriken veride gizli kalan örüntüleri arar.',f'''
<section class="hero iki" data-harita="giris"><div class="wrap">
<div><h1>Tekrar eden işi sisteme, biriken veriyi yol haritasına çeviriyoruz.</h1>
<p class="lead">Ekibinizin iş yükünü ve hataları yapay zekâyla azaltıyoruz. Verinizde gizli kalan örüntüleri ortaya çıkarıyor, sıradaki adımı bu bulgulara göre birlikte seçiyoruz.</p>
<div class="cta"><a class="btn" href="iletisim.html" data-goatcounter-click="cta-hero-analiz">Ücretsiz sektör raporu isteyin</a><a class="btn ghost" href="hizmetler.html">Hizmetlerimiz</a></div></div>
<div>{harita(True)}{ANAHTAR}</div>
</div></section>
{DONGU}
<section class="sik" id="hesap"><div class="wrap"><div class="hesap"><form><h2>Bu iş size ayda kaç saate mal oluyor?</h2>
<label><span>Ayda kaç kez yapılıyor? <output>400</output></span><input type="range" name="adet" min="10" max="2000" step="10" value="400"></label>
<label><span>Bir tanesi kaç dakika sürüyor? <output>6</output></span><input type="range" name="dk" min="1" max="120" step="1" value="6"></label>
<label><span>Ne kadarı sisteme devredilebilir? <output>%50</output></span><input type="range" name="pay" min="10" max="90" step="5" value="50"></label></form>
<div class="sonuc" aria-live="polite"><p class="bugun"><b data-h="saat">40 saat</b> <span>bugün her ay bu işe gidiyor</span></p><div class="terazi2" aria-hidden="true"><i></i></div><p><b data-h="kalan">20 saat</b> <span>devredilirse başka işe kalır, yaklaşık <em data-h="gun">2,5 iş günü</em></span></p><p class="hnot">Ön hesaptır, kesin süre keşifte ölçülür.</p><a class="btn" href="iletisim.html" data-goatcounter-click="cta-hesap">Bu iş için rapor isteyin</a></div></div></div></section>
<section class="dark" id="ornek"><div class="wrap ornek"><div><h2>İlk adım: firmanıza özel sektör raporu.</h2><p class="alt">Bize yazdığınızda, görüşmeden önce ücretsiz gönderiyoruz. İlk sayfasının örneğini burada görebilirsiniz. Sektörünüzü seçerek ilgili örneği inceleyin.</p>
<div class="cipler" role="group" aria-label="Sektör">{"".join(f'<button type="button" data-s="{x[0]}" aria-pressed="{"true" if n==0 else "false"}">{E(x[1])}</button>' for n,x in enumerate(SEKTOR))}</div>
<a class="btn" id="ornek-git" href="iletisim.html?sektor=makine" data-goatcounter-click="cta-rapor">Bu sektör için rapor isteyin</a><p class="sekt-bag">Ayrıntısı: {" · ".join(f'<a href="{SS[k]["dosya"]}">{E(n)}</a>' for k,n in (("makine","Makine"),("gida","Gıda"),("lojistik","Lojistik"),("tekstil","Tekstil")))}</p></div>
<div class="kagitlar" aria-live="polite">{"".join(kagit(x) for x in SEKTOR)}</div></div></section>
{VOZET}
<section class="dark" id="surec"><div class="wrap"><div class="head"><h2>Rapordan çalışan sisteme dört adım</h2></div><ol class="adim4">{"".join(f'<li><b>{a}</b><h3>{b}</h3><p>{c}</p></li>' for a,b,c in ADIM4)}</ol><a class="ok" href="hizmetler.html">Hizmetlerin kapsamı →</a></div></section>
<section id="ekip"><div class="wrap ekip-ozet"><div><h2>Tek sorumlu, on bir yapay zekâ ajanı.</h2>
<p class="denetci">Analiz, geliştirme, test ve izleme tek elden yürütülür. Çalışma boyunca doğrudan kurucu Buğra Günay ile görüşürsünüz.</p>
<p class="orn">Örnek: bir teklif otomasyonu talebi</p>
<ol class="iz"><li data-d="1"><b>Talep alınır.</b> Teklif hazırlama süresinin üç günden kısaltılması istenir.</li><li data-d="2"><b>Hedef belirlenir.</b> Süreç yerinde incelenir, ölçülecek sonuç kurucu tarafından tanımlanır.</li><li data-d="3"><b>Çözüm geliştirilir.</b> Ajanlar analiz, geliştirme, test ve izleme görevlerini yürütür.</li><li data-d="4"><b>Sistem devreye alınır.</b> Kurucunun onayladığı çözüm ekibinizle birlikte kullanıma açılır.</li></ol>
<a class="ok" href="ekip.html">Ekibi ve görev tanımlarını inceleyin →</a></div>
<div class="iz-maket"><img src="img/ajan/hepsi.webp?v={V}" alt="Özdevin ekibinin maketi: ortada kurucu, çevresinde dört birim" width="1100" height="720" loading="lazy">{"".join(f'<i data-d="{d}" style="left:{x}%;top:{y}%">{n}</i>' for d,n,x,y in ((2,2,41,47),(3,3,33,28),(3,3,74,63),(3,3,50,85),(3,3,25,63),(4,4,41,47)))}</div></div></section>
''',ld(ORG))

# ---------------- hizmetler
hz=''.join(f'<article class="hizmet" id="{i}"><div><h2>{E(a)}</h2><span class="sure">{E(s)}</span></div><div><p>{E(g)}</p><ul class="liste">{li(y)}</ul><p class="cikti"><b>Teslim edilen:</b> {E(c)}</p></div></article>' for i,a,s,g,y,c in HIZMET)
cz=''.join(f'<div><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a,b in COZUM)
va=''.join(f'<article data-id="{i}"><h3>{E(b)}</h3><p>{E(p)}</p><ul class="liste">{li(l)}</ul></article>' for i,a,b,p,l in VERI)
vb=''.join(f'<button type="button" data-v="{i}" aria-pressed="false">{E(a)}</button>' for i,a,*_ in VERI)
sayfa('hizmetler.html','Yapay Zekâ ve İş Süreci Otomasyonu Hizmetleri · Özdevin','Ücretsiz sektör raporu, iki haftalık süreç ve veri keşfi, yapay zekâ otomasyonu geliştirme, aylık izleme ve örüntü taraması. Bulut, hibrit veya tamamen yerel kurulum.',f'''
<section class="sayfa"><div class="wrap"><h1>Sektör raporundan sürekli izlemeye dört hizmet</h1><p>Hizmetler birbirini izler. Her aşamanın sonunda somut bir çıktı teslim edilir, sonraki aşamaya geçme kararı size aittir.</p></div></section>
<section><div class="wrap">{hz}</div></section>
<section class="sik" id="kesif-ici"><div class="wrap"><div class="ikili"><div class="card"><h2>Keşif için neye ihtiyaç duyarız?</h2><ul class="liste">{"".join(f"<li>{E(x)}</li>" for x in ISTER)}</ul></div><div class="card o"><h2>İki haftanın sonunda ne teslim edilir?</h2><ul class="liste">{"".join(f"<li>{E(x)}</li>" for x in KALIR)}</ul></div></div></div></section>
<section class="sik" id="fiyat"><div class="wrap"><div class="head"><h2>Fiyat neye göre belirlenir?</h2><p>Sektör raporu ve ilk görüşme ücretsizdir. Keşfin fiyatı sabittir. Geliştirmenin fiyatı keşifte görülen işe göre çıkar ve en çok şu dördü etkiler.</p></div><div class="grid g4">{"".join(f'<div class="card"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a,b in FIYAT)}</div><p class="fiyat-not">Model kullanımı, sunucu ve bakım giderleri kurulum bedelinden ayrıdır.</p></div></section>
<section class="sik"><div class="wrap"><div class="head"><h2>Neler kuruyoruz?</h2><p>İşletmenize göre birleştirdiğimiz parçalar. Her biri işi yürütürken kaydını da tutar.</p></div><div class="cozum">{cz}</div></div></section>
<section class="dark" id="veri"><div class="wrap"><div class="head"><h2>Veriniz nerede işlenir?</h2><p>İhtiyacınıza göre üç kurulum seçeneği sunuyoruz. Çalışma öncesinde karşılıklı gizlilik sözleşmesi imzalanır.</p></div><div class="veri v-hibrit">{vsvg}<div><div class="anahtar" role="group" aria-label="Kurulum seçeneği">{vb}</div>{va}</div></div></div></section>
''',ld({"@context":"https://schema.org","@type":"ItemList","itemListElement":[{"@type":"ListItem","position":n+1,"item":{"@type":"Service","name":h[1],"description":h[3],"provider":{"@id":U+"#org"},"areaServed":"İzmir","url":U+"hizmetler.html#"+h[0]}} for n,h in enumerate(HIZMET)]}))

# ---------------- departmanlar
pan=''.join(f'<article data-id="{i}"><p class="sk"></p><h2>{E(a)}</h2><p class="cumle">{E(c)}</p><h3>Sık yaşanan sorunlar</h3><dl>{"".join(f"<dt>{E(x)}</dt><dd>{E(y)}</dd>" for x,y in s)}</dl><h3>Ne kurulabilir?</h3><ul>{li(z)}</ul><h3>Veride ne aranır?</h3><p class="ara">{E(ORT[i])}</p><p class="olcu"><b>Neyi ölçeriz:</b> {E(o)}</p></article>' for i,a,c,s,z,o in DEPT)
ad={d[0]:d[1] for d in DEPT}
cip='<button type="button" aria-pressed="true">Hepsinde ortak</button>'+''.join(f'<button type="button" aria-pressed="false" data-s="{i}" data-odak="{",".join(o)}" data-neden="{E(n+" Öncelikli departmanlar: "+", ".join(ad[k] for k in o)+".")}">{E(a)}</button>' for i,a,o,n in SEKTOR)
sayfa('departmanlar.html','Departmanlara Göre Yapay Zekâ Kullanım Alanları · Özdevin','Sanayi işletmelerinin ortak dokuz departmanı, her birinin sık yaşadığı süreç sorunları, kurulabilecek yapay zekâ çözümleri ve veride aranabilecek örüntüler. Etkileşimli 3D harita.',f'''
<section class="sayfa" style="padding:44px 0 24px"><div class="wrap"><h1>Sektör değişir, departmanlar aynı kalır.</h1><p>Sık yaşanan sorunlar ve veride incelenecek konular ise sektöre göre değişir. Sektörünüzü ve departmanı seçin.</p></div></section>
<section class="kesif" data-harita="tam"><div class="wrap"><div><div class="cipler" role="group" aria-label="Sektör">{cip}</div><p class="neden" aria-live="polite">Bu dokuz birim, dört sektördeki işletmelerin ortak kümesi. Sektörünüzü seçtiğinizde öncelikli departmanlar vurgulanır.</p><p class="sekt-bag">Sektör sayfaları: {' · '.join(f'<a href="{h}">{E(n)}</a>' for h,n in ALT[:4])}</p>{harita()}{ANAHTAR}</div><div class="panel">{pan}</div></div></section>
<script type="application/json" id="ors">{json.dumps(ORS,ensure_ascii=False,separators=(",",":"))}</script>
<script type="application/json" id="sd">{json.dumps(SD,ensure_ascii=False,separators=(",",":"))}</script>
''')

# ---------------- vakalar
vk=''.join(f'''<article class="vaka" id="{i}"><header><div><p class="vt">{E(t)}</p><h2>{E(b)}</h2></div><p class="vr"><b>{E(r[0])}</b><span>{E(r[1])}</span><small>{E(by)}</small></p></header><ol class="vy">{"".join(f"<li><h3>{E(x)}</h3><p>{E(y)}</p></li>" for x,y in ad4)}</ol><div class="biz"><div><h3>Benzer bir işte önerdiğimiz başlangıç</h3><ol>{li(bz)}</ol></div><div><h3>Önerdiğimiz ölçü</h3><p>{E(ol)}</p><p class="vk">Kaynak: <a href="{E(k[1])}" target="_blank" rel="noopener">{E(k[0])}</a></p></div></div></article>''' for i,b,t,r,by,ad4,bz,ol,k in VAKA)
sayfa('vakalar.html','Sanayide Yapay Zekâ ve Otomasyon: Uygulama Örnekleri · Özdevin','Makine, gıda ve tekstil sanayisinden yapay zekâ ve otomasyon örnekleri: sorun, uygulanan çözüm, elde edilen sonuç ve benzer bir işletme için önerilen başlangıç.',f'''
<section class="sayfa"><div class="wrap"><h1>Sanayide yapay zekâ ve otomasyon örnekleri</h1><p>Kamuya açık kaynaklardan incelediğimiz uygulamalar. Her birinde sorunu, çözümü ve sonucu özetledik, 20–250 çalışanlı bir işletme için önerdiğimiz başlangıcı ekledik.</p></div></section>
<section><div class="wrap vakalar">{vk}{IMZA}</div></section>
''',ld({"@context":"https://schema.org","@type":"Article","headline":"Sanayide yapay zekâ ve otomasyon: uygulama örnekleri","inLanguage":"tr-TR","datePublished":"2026-12-28","author":{"@type":"Person","@id":U+"#bugra","name":"Buğra Günay"},"publisher":{"@id":U+"#org"},"url":U+"vakalar.html","citation":[v[8][1] for v in VAKA]}))

# ---------------- 5N1K
yz=''.join(f'<button type="button" data-i="{n}" aria-pressed="false">{E(q[1])}</button>' for n,q in enumerate(SORU))
cv=''.join(f'<article data-id="{i}"><h2>{E(q)}</h2><p class="kisa">{E(k)}</p><p>{E(a)}</p><dl>{"".join(f"<div><dt>{E(x)}</dt><dd>{E(y)}</dd></div>" for x,y in d)}</dl></article>' for i,q,k,a,d in SORU)
sq=''.join(f'<div class="sg"><h3>{g}</h3><div class="faq">'+''.join(f'<details class="card"><summary>{E(a)}</summary><p>{E(b)}</p></details>' for a,b in SSS[x:y])+'</div></div>' for g,x,y in (('Başlangıç',0,3),('Veri',3,5),('Kurulum',5,8),('Ücret ve destek',8,10)))
assert len(SSS)==10
sayfa('5n1k.html','Yapay Zekâ Otomasyonu Nedir? Sık Sorulan Sorular · Özdevin','Yapay zekâ otomasyonu nedir, hangi işlerde kullanılır, veriler dışarı çıkar mı? Özdevin ne yapar, nerede çalışır, ne kadar sürer, nasıl ilerler, neden gerekir, kim yapar? Altı soruda kısa cevaplar ve sık sorulan sorular.',f'''
<section class="sayfa" style="padding-bottom:20px"><div class="wrap"><h1>Altı soruda Özdevin</h1></div></section>
<section class="dark" style="padding:8px 0 80px"><div class="wrap"><div class="cipler" role="group" aria-label="Sorular">{yz}</div><div class="kup-alan"><div class="sahne2"><div class="kup">{yz.replace("<button ","<button tabindex=-1 ")}</div></div><div class="cevap" aria-live="polite">{cv}</div></div></div></section>
<section id="sss"><div class="wrap"><div class="head"><h2>Sık sorulan sorular</h2></div>{sq}<aside class="vbag son"><p><b>Kaynaklar:</b> Devlet desteklerini ve yapay zekâ kurallarını sade bir dille özetledik.</p><p><a class="ok" href="{MEVZUAT}">Yapay zekâ mevzuatı →</a> <a class="ok" href="{DSAYFA}">KOBİ destekleri →</a></p></aside></div></section>
''',ld({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in SSS]}))

# ---------------- ekip
def dg(a,c=''):return f'<button type="button" class="dugum {c}" data-id="{a[0]}" aria-pressed="false"><img src="img/ajan/{a[0]}.webp?v={V}" alt="" width="560" height="640" loading="lazy"><span><b>{E(a[2])}</b><small>{E(a[3])}</small></span></button>'
bir=''.join(f'<div class="birim"><h3>{b}</h3>{"".join(dg(a) for a in AJAN if a[1]==b)}</div>' for b in ('Keşif','Geliştirme','Güvence','Takip'))
def dt(a):return f'''<article data-id="{a[0]}"><div class="kimlik"><img src="img/ajan/{a[0]}.webp?v={V}" alt="" width="560" height="640" loading="lazy"><div><h3 class="ad">{E(a[2])}</h3><p class="gorev">{E(a[3])}</p><p class="rozet">Yapay zekâ ajanı · {BIRIM[a[1]]}</p></div></div><p class="cumle">{E(a[4])}</p><p>{E(a[5])}</p><h4>Yetkinlikleri</h4><ul>{"".join(f"<li><b>{E(x)}.</b> {E(y)}</li>" for x,y in a[6])}</ul><p class="olcu"><b>Girdi:</b> {E(a[7])}<br><b>Çıktı:</b> {E(a[8])}</p></article>'''
KURUCU='<article data-id="kurucu"><div class="kimlik foto"><img src="img/bugra-gunay.jpg" alt="Buğra Günay" width="112" height="112"><div><h3 class="ad">Buğra Günay</h3><p class="gorev">Kurucu</p></div></div><p class="cumle">Hedefi belirler, sonuçları onaylar, sorumluluğu üstlenir.</p><p>İhtiyacı yerinde inceler ve çalışmanın başından sonuna kadar muhatabınızdır. Ajanların çalışmasını yönetir ve sonuçları onaylar.</p><h4>Yetkinlikleri</h4><ul><li><b>Yapay zekâ otomasyonu.</b> Belge, veri ve iş akışlarını otomatikleştiren sistemler kurar.</li><li><b>Yazılım.</b> 2019’dan beri mobil ve web ürünleri geliştiriyor.</li><li><b>Süreç analizi.</b> Gecikme ve hata noktalarını yerinde belirler.</li></ul><p class="olcu"><a class="ok" style="margin:0" href="#bugra">Ayrıntılı özgeçmiş →</a></p></article>'
kur=f'''<div class="card person kurucu-bio"><div><img src="img/bugra-gunay.jpg" alt="Buğra Günay" width="120" height="120"><h3>Buğra Günay</h3><p class="role">Kurucu · Süreç analizi ve otomasyon</p><a class="li" data-goatcounter-click="linkedin-bugra" href="https://www.linkedin.com/in/bgunay/" target="_blank" rel="noopener">LinkedIn →</a><h4>Uzmanlık alanları</h4><ul class="uzm"><li>Süreç analizi</li><li>Yapay zekâ otomasyonu</li><li>Veri analizi</li><li>Web ve mobil yazılım</li><li>Sistem entegrasyonu</li></ul></div><div class="kb-sag"><p>İşletmenin süreçlerini yerinde inceler, uygun çözümü tasarlar ve mevcut sistemlere bağlayarak devreye alır. Yapay zekâ ajanlarının çalışmasını yönetir, sonuçları onaylar.</p><p>2019’dan beri kendi yazılım ürünlerini tasarlıyor ve geliştiriyor. İşinin tekrar eden bir bölümünü, geliştirdiği yapay zekâ destekli otomasyonla yürütüyor. Önerdiği yöntemi önce kendi işinde uyguladı.</p><h4>Projenizde üstlendiği işler</h4><dl class="ust4"><div><dt>Keşif</dt><dd>Süreci yerinde izler, işi yapan çalışanlarla görüşür, süreyi ve hatayı ölçer.</dd></div><div><dt>Tasarım</dt><dd>Hangi işin nasıl otomatikleşeceğini ve hangi verinin inceleneceğini belirler.</dd></div><div><dt>Kurulum</dt><dd>Çözümü ERP, e-posta ve dosyalara bağlar, ekibinize kullanımını gösterir.</dd></div><div><dt>Takip</dt><dd>Sonuçları her ay raporlar, sıradaki adımı bulgulara göre önerir.</dd></div></dl></div></div>'''
sayfa('ekip.html','Ekip: Buğra Günay ve On Bir Yapay Zekâ Ajanı · Özdevin','Özdevin ekibi: kurucu Buğra Günay ve keşif, geliştirme, güvence ve takip birimlerinde görev alan on bir yapay zekâ ajanı. Görevleri ve yetkinlikleri.',f'''
<section class="sayfa" style="padding:44px 0 24px"><div class="wrap"><h1>Bir kurucu, on bir yapay zekâ ajanı</h1><p>Araştırmayı, veri analizini, geliştirmeyi, testi ve raporlamayı ajanlar yürütür. Karar ve sorumluluk kurucu Buğra Günay’dadır. Görev tanımını görmek için ekipten birini seçin.</p></div></section>
<section class="kesif ekip-sahne"><div class="wrap"><div><div class="harita kadro"><canvas aria-hidden="true"></canvas>{"".join(f'<span class="bn" data-birim="{k}">{b}</span>' for k,b in (("kesif","Keşif"),("gelistirme","Geliştirme"),("guvence","Güvence"),("takip","Takip")))}<button type="button" class="et" data-ajan="kurucu" aria-pressed="false">Buğra Günay</button>{"".join(f'<button type="button" class="et" data-ajan="{a[0]}" aria-pressed="false">{E(a[2])}</button>' for a in AJAN)}</div>
<div class="durum"><button type="button" class="btn" id="oynat">Akışı oynat</button><p aria-live="polite" id="akis-yazi">Bir teklif otomasyonu talebinin ekipte izlediği yol.</p></div></div>
<div class="panel" id="kunye"><h2 class="gizli">Ekip künyesi</h2>{KURUCU}{"".join(dt(a) for a in AJAN)}</div></div></section>
<section class="ekip"><div class="wrap"><div class="head"><h2>Organizasyon yapısı</h2></div>
<div class="sema"><button type="button" class="dugum kurucu" data-id="kurucu" aria-pressed="false"><img src="img/bugra-gunay.jpg" alt="" width="46" height="46"><span><b>Buğra Günay</b><small>Kurucu</small></span></button><div class="hat"></div>{dg(AJAN[0],"ust")}<div class="hat"></div><div class="birimler">{bir}</div></div>
</div></section>
<section id="neden"><div class="wrap"><div class="head"><h2>Neden bu yapıyla çalışıyoruz?</h2></div><div class="grid yapi4"><div class="card"><h3>Sahada gören, çözümü de kurar</h3><p>Süreci yerinde inceleyen kişi, çözümü geliştiren ve sonucu raporlayan kişidir. Bilgi satıştan analiste, analistten yazılımcıya aktarılırken kaybolmaz.</p></div><div class="card"><h3>Ajanlar kapasiteyi büyütür</h3><p>Araştırma, veri analizi, geliştirme ve test aynı anda ilerler. Kurucu zamanını sahaya, kararlara ve kontrole ayırır.</p></div><div class="card"><h3>Bütçe çözüme gider</h3><p>Arada proje yöneticisi ve satış katmanı yoktur. Ödediğiniz ücret, işin kendisine harcanır.</p></div><div class="card"><h3>Sistem işletmenizde kalır</h3><p>Kaynak kod, kurulum bilgileri ve kullanım kılavuzu teslim edilir. Sistemi kendi ekibiniz ya da başka bir yazılımcı da sürdürebilir.</p></div></div></div></section>
<section id="yetki"><div class="wrap"><div class="head"><h2>Görev ve onay düzeni</h2><p>Tekrar eden işleri ajanlar yürütür, karar gerektiren adımlar insana sunulur.</p></div>
<div class="yetki"><div class="y1"><h3>Kendisi yürütür</h3><ul><li>Belgeleri okur, veriye dönüştürür.</li><li><b>Veriler arasındaki örüntüleri arar.</b> Tekrar eden gecikmeleri, sapmaları ve ilişkileri inceler, bulguyu dayandığı kayıtlarla sunar.</li><li>Süreyi hesaplar, taslağı hazırlar.</li><li>Çözümü ve bulguları gerçek veriyle test eder.</li><li>Raporu hazırlar.</li></ul></div>
<div class="y2"><h3>Onaya sunar</h3><ul><li>Okunamayan alanlar</li><li>Kapsam değişiklikleri</li><li>Canlı sisteme kayıt</li><li>Bulguların iş açısından değeri</li></ul>
<div class="onay" id="onay"><small>Örnek onay isteği</small><div class="kim"><img src="img/ajan/belge.webp?v={V}" alt="" width="560" height="640" loading="lazy"><p><b>Mercek</b> · Belge Uzmanı<br>Fatura, 3. satır: tutar net okunamadı. Doğru değeri seçin.</p></div><div class="sec"><button type="button">1.250,00</button><button type="button">1.280,00</button></div><p class="son" role="status"></p></div></div></div></div></section>
<section id="bugra" class="sik"><div class="wrap"><div class="head" style="margin-bottom:28px"><h2>Kurucu</h2></div>{kur}</div></section>
<script type="application/json" id="akis">{json.dumps(AKIS,ensure_ascii=False)}</script>
''',ld({"@context":"https://schema.org","@type":"AboutPage","name":"Özdevin ekibi","url":U+"ekip.html","about":{"@id":U+"#org"}}))

# ---------------- özdevin (isim)
sayfa('ozdevin.html','Özdevin ne demek? · Özdevin','Özdevin adı “öz” (kendi) ve “devinmek” (hareket etmek) sözcüklerinden gelir ve otomasyonun Türkçe karşılığıdır. 1971’den bugüne kelimenin geçmişi, ve logomuzun anlamı.',f'''
<section class="isim"><div class="wrap"><div><h1>Özdevin: kendi kendine hareket eden</h1><p>Bir işin sürekli müdahale gerektirmeden ilerlemesi. Yaptığımız işi en kısa biçimde bu kelime tanımlıyor.</p></div><div class="simge"><canvas role="img" aria-label="Dönen Ö simgesi: halkanın içinde bir top kendi kendine dönüyor"></canvas></div></div></section>
<section><div class="wrap"><div class="hece"><div><b>öz</b><span>Kendi. Özgüven, özveri ve özçekimdeki “öz”.</span></div><i>+</i><div><b>devin</b><span>Devinmek: hareket etmek. Devinim: hareket.</span></div><i>=</i><div><b>özdevin</b><span>Kendi kendine devinen. Otomasyonun Türkçesi.</span></div></div></div></section>
<section class="sik" id="gecmis"><div class="wrap"><div class="head" style="margin-bottom:32px"><h2>“Bilgisayar” ve “yazılım” ile aynı listeden</h2></div><div class="gecmis"><ol>
<li><b>1971</b><p>Hacettepe Üniversitesi’nden Aydın Köksal, bilgisayar derslerinin İngilizce sözcüklere boğulduğunu, bunun yeni başlayanı konudan uzaklaştırdığını yazıyor. Çare olarak <a href="https://eski.emo.org.tr/ekler/5b3d8dadd770c46_ek.pdf?dergi=373" target="_blank" rel="noopener">Türkçe Bilişim Sözleri</a> listesini yayımlıyor. “Özdevin” de bu listede.</p></li>
<li><b>1981</b><p>Kelime, Türk Dil Kurumunun yayımladığı Bilişim Terimleri Sözlüğü’nde tanımıyla yer alıyor: “Bir sürecin, özdevimli araçlar kullanılarak gerçekleştirilmesi.” Özdevimli, bugünkü dille otomatik.</p></li>
<li><b>Bugün</b><p>Bilgisayar, yazılım, donanım ve bellek günlük dile yerleşti, özdevin geride kaldı. TDK’nın Güncel Türkçe Sözlük’ünde yer almıyor. Biz bu kelimeyi yeniden kullanıma alıyoruz.</p></li></ol>
<figure><dl><div><dt>bilgisayar</dt><dd>computer</dd></div><div><dt>yazılım</dt><dd>software</dd></div><div><dt>donanım</dt><dd>hardware</dd></div><div><dt>bellek</dt><dd>memory</dd></div><div class="o"><dt>özdevin</dt><dd>automation</dd></div></dl><figcaption>1971 listesinden beş sözcük</figcaption></figure></div></div></section>
<section class="sik"><div class="wrap"><div class="duz"><div class="head" style="margin-bottom:20px"><h2>Neden bu isim?</h2></div><p>“Otomasyon” deyince akla robot kollar geliyor. Oysa bir işletmede en çok zamanı, kimsenin fark etmediği küçük işler alıyor: aranan dosya, hatırlatılan onay, üçüncü kez girilen fatura.</p><p>Bu işlerin durduğu yerden kendi kendine ilerlemesini istiyoruz. Türkçe, söylenişi kolay ve anlamı doğrudan işe bakan bir kelime aradık. Özdevin’i bulduk.</p></div></div></section>
<section class="sik" id="logo"><div class="wrap"><div class="report"><div class="logo-iz"><img src="img/logo.svg?v=4" alt="Özdevin logosu" style="width:100%;height:auto"><i aria-hidden="true"></i></div><div><h2>Logo ne anlatıyor?</h2><p><b>Halka işletmenizdir.</b> Bütün süreç bu sınırın içinde yürür.</p><p style="margin-top:12px"><b>İki nokta departmanlardır.</b> İş çoğu zaman ikisinin arasında bekler.</p><p style="margin-top:12px"><b>Çizgi bizim işimizdir.</b> İki nokta bağlanınca iş kendi kendine yürür.</p></div></div></div></section>
''')

# ---------------- iletişim
opt=''.join(f'<option value="{x[0]}">{E(x[1])}</option>' for x in SEKTOR)
hazir={x[0]:[SD[x[0]][k][1][0][0] for k in x[2]]+[SD[x[0]][x[2][0]][1][1][0]] for x in SEKTOR};hazir['diger']=['Rapor bir gün alıyor','Teklif günlerce bekliyor','Aynı veri beş belgede','İş takibi elden']
for k in hazir:hazir[k]+=['Aynı hata tekrar ediyor','Biriken verinin incelenmesini istiyoruz']
sayfa('iletisim.html','İletişim ve Ücretsiz Sektör Raporu · Özdevin','Ücretsiz ilk görüşme ve firmanıza özel sektör raporu için Özdevin’e yazın. İzmir ve çevresi.',f'''
<section class="dark ilet"><div class="wrap"><div class="ust"><h1>Sürecinizi ya da verinizle ilgili sorunuzu yazın.</h1></div>
<div class="yan"><ol class="iz acik"><li><b>Talebinizi iletirsiniz.</b> Birkaç cümlelik açıklama yeterlidir.</li><li><b>Raporunuz hazırlanır.</b> Firmanıza özel sektör raporunu ilk dönüşümüzde ücretsiz göndeririz.</li><li><b>Görüşme yapılır.</b> İlk görüşme bir saat sürer ve ücretsizdir.</li></ol>
<dl><div><dt>E-posta</dt><dd><button type="button" class="revealbtn gz" data-g="p">Adresi göster</button></dd></div><div><dt>Telefon</dt><dd><button type="button" class="revealbtn gz" data-g="n">Numarayı göster</button></dd></div><div><dt>Bölge</dt><dd>İzmir ve çevresi</dd></div></dl></div>
<form id="f" class="panel" novalidate><div class="cift"><label>Adınız soyadınız<input name="ad" required autocomplete="name"></label><label>Firma<input name="firma" required autocomplete="organization"></label></div><div class="cift"><label>Sektör<select name="sektor">{opt}<option value="diger">Diğer</option></select></label><label>Telefon veya e-posta<input name="iletisim" required></label></div>
<div class="hz"><span id="hz-l">Sık iletilen konular. Seçtiğiniz konu mesaja eklenir.</span><div id="hazir" role="group" aria-labelledby="hz-l"></div></div>
<label>Süreç ya da veriyle ilgili talebiniz<textarea name="mesaj" placeholder="Örn. teklif hazırlamak üç gün sürüyor. Ya da: gecikmeler neden hep aynı ay artıyor?"></textarea></label><p id="uyari" role="alert"></p><button class="btn" type="submit">E-postayı hazırla</button><p class="small">E-posta uygulamanız mesaj yazılmış olarak açılır, göndermek size kalır. <a href="kisisel-veriler.html">Bilgilerinizi nasıl kullanıyoruz?</a></p>
<div id="yedek" hidden><p><b>E-posta uygulamanız açılmadıysa</b> mesajı kopyalayıp şu adrese gönderin: <button type="button" class="gz" data-g="p">E-posta adresini göster</button></p><pre></pre><button type="button" class="revealbtn">Mesajı kopyala</button></div></form></div></section>
<script type="application/json" id="hazir-v">{json.dumps(hazir,ensure_ascii=False)}</script>
''',ld({"@context":"https://schema.org","@type":"ContactPage","url":U+"iletisim.html","about":{"@id":U+"#org"}}))

# ---------------- sektör sayfaları
VBAG={'makine':[('parca','Eksik parçayı önceden görmek'),('cizim','Doğru çizimi sormadan bulmak'),('vinc','Özel vinci baştan çizmemek')],'gida':[('firin','Fırında iade ekmeği azaltmak')],'tekstil':[('kompresor','Kompresör durmadan önce haber vermek')],'lojistik':[]}
def vb1(k):
    return '' if not VBAG[k] else f'''<aside class="vbag"><p><b>Benzer işletmelerde ne yapıldı?</b> Kamuya açık kaynaklardan incelediğimiz uygulamalar.</p><p>{"".join(f'<a class="ok" href="vakalar.html#{v}">{E(t)} →</a>' for v,t in VBAG[k])}</p></aside>'''
def bolum(x,k,b='h3'):
    c,p,z,o=SD[x][k]
    return f'''<article class="card dep" id="{k}"><{b}>{E(DD[k][1])}</{b}><p class="cumle">{E(c)}</p><h4>Sık yaşanan sorunlar</h4><dl>{"".join(f"<dt>{E(q)}</dt><dd>{E(a)}</dd>" for q,a in p)}</dl><h4>Ne kurulabilir?</h4><ul class="liste">{"".join(f"<li>{E(q)}</li>" for q in z)}</ul><h4>Veride ne aranır?</h4><p>{E(ORS[x][k])}</p><p class="olcu"><b>Neyi ölçeriz:</b> {E(o)}</p></article>'''
def kapali(x,k):
    a=bolum(x,k).replace('<article class="card dep"','<details class="card dep kp"').replace('</article>','</details>')
    h=f"<h3>{E(DD[k][1])}</h3>";c=f'<p class="cumle">{E(SD[x][k][0])}</p>'
    assert h+c in a
    return a.replace(h+c,f'<summary><h3>{E(DD[k][1])}<i>{E(SD[x][k][0])}</i></h3></summary>')
def yayin(d,tur):
    u=U+d['dosya']
    return ld({"@context":"https://schema.org","@graph":[{"@type":"WebPage","@id":u,"url":u,"name":d['h1'],"description":d['ozet'],"inLanguage":"tr-TR","datePublished":TARIH[0],"dateModified":TARIH[0],"author":{"@type":"Person","@id":U+"#bugra","name":"Buğra Günay"},"publisher":{"@type":"ProfessionalService","@id":U+"#org","name":"Özdevin","url":U}},{"@type":"Service","name":d['h1'],"serviceType":tur,"provider":{"@id":U+"#org"},"areaServed":[{"@type":"City","name":"İzmir"},{"@type":"City","name":"Manisa"}],"url":u},faqld(d['sss'])]})
for x in SEKTOR:
    d=SS[x[0]];diger=[k[0] for k in DEPT if k[0] not in x[2]]
    sayfa(d['dosya'],d['baslik'],d['ozet'],f'''
<section class="sayfa"><div class="wrap"><h1>{E(d['h1'])}</h1><p>{E(d['giris'])}</p><p style="margin-top:26px"><a class="btn" href="iletisim.html?sektor={x[0]}" data-goatcounter-click="cta-rapor">Ücretsiz sektör raporu isteyin</a></p></div></section>
<section><div class="wrap"><div class="head"><h2>Öncelikli departmanlar</h2><p>{E(x[3])} Bu nedenle öncelik şu üç departmandadır.</p></div><div class="depler uc">{"".join(bolum(x[0],k) for k in x[2])}</div></div></section>
<section class="sik"><div class="wrap"><div class="head" style="margin-bottom:28px"><h2>{E(YOL[x[0]][0])}</h2><p>Örnek akış.</p></div><ol class="yolcu">{"".join(f'<li{" class=soru" if a=="Soru sorulur" else ""}><b>{E(a)}</b><p>{E(b)}</p></li>' for a,b in YOL[x[0]][1])}</ol></div></section>
<section class="sik"><div class="wrap"><div class="head"><h2>Diğer altı departman</h2></div><div class="depler">{"".join(kapali(x[0],k) for k in diger)}</div></div></section>
<section class="dark"><div class="wrap"><div class="head"><h2>Dokuz departman tek tabloda</h2></div><p class="kaydir" aria-hidden="true">Tabloyu yana kaydırın →</p><div class="tablo" tabindex="0" role="region" aria-label="Departman tablosu"><table><thead><tr><th scope="col">Departman</th><th scope="col">Sık yaşanan sorun</th><th scope="col">Kurulabilecek çözüm</th><th scope="col">Ölçü</th></tr></thead><tbody>{"".join(f'<tr><th scope="row"><a href="#{k}">{E(DD[k][1])}</a></th><td>{E(SD[x[0]][k][1][0][0])}</td><td>{E(SD[x[0]][k][2][0])}</td><td>{E(SD[x[0]][k][3])}</td></tr>' for k in x[2]+diger)}</tbody></table></div></div></section>
<section><div class="wrap">{vb1(x[0])}<div class="head"><h2>Sık sorulan sorular</h2></div>{faq(d['sss'])}{IMZA}</div></section>
<section class="sik"><div class="wrap"><div class="head" style="margin-bottom:24px"><h2>Diğer sektörler</h2></div>{kartlar(x[0])}</div></section>
''',yayin(d,x[1]+" için yapay zekâ ve otomasyon"))

# ---------------- İzmir
IZ['dosya']=IZMIR
sayfa(IZMIR,IZ['baslik'],IZ['ozet'],f'''
<section class="sayfa"><div class="wrap"><h1>{E(IZ['h1'])}</h1><p>{E(IZ['giris'])}</p><p style="margin-top:26px"><a class="btn" href="iletisim.html" data-goatcounter-click="cta-rapor">Ücretsiz sektör raporu isteyin</a></p></div></section>
<section><div class="wrap"><div class="head"><h2>Yerinde çalışmanın katkısı</h2></div><div class="depler uc">{"".join(f'<div class="card"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a,b in IZ['neden'])}</div></div></section>
<section class="sik"><div class="wrap"><div class="head"><h2>İzmir’de hangi sektörlere odaklanıyoruz?</h2><p>Her sektörün sayfasında dokuz departmanın sorunları, kurulabilecek çözümler ve ölçüler yer alır.</p></div>{kartlar()}</div></section>
<section class="dark"><div class="wrap"><div class="head"><h2>Hazır yazılım mı, danışmanlık mı, özel otomasyon mu?</h2><p>Üçü de doğru cevap olabilir. Hangisinin uygun olduğu, işinizin ne kadar standart olduğuna bağlıdır.</p></div><p class="kaydir" aria-hidden="true">Tabloyu yana kaydırın →</p><div class="tablo" tabindex="0" role="region" aria-label="Karşılaştırma tablosu"><table><thead><tr>{"".join(f'<th scope="col">{E(c)}</th>' if c else '<td></td>' for c in IZ['karsi'][0])}</tr></thead><tbody>{"".join('<tr><th scope="row">'+E(r[0])+'</th>'+"".join(f"<td>{E(c)}</td>" for c in r[1:])+'</tr>' for r in IZ['karsi'][1])}</tbody></table></div></div></section>
<section><div class="wrap"><div class="head"><h2>Sık sorulan sorular</h2></div>{faq(IZ['sss'])}{IMZA}</div></section>
''',yayin(IZ,"Yapay zekâ ve otomasyon danışmanlığı"))

# ---------------- kişisel veriler
KV=[('Veri sorumlusu kim?','<p>Buğra Günay (Özdevin). İzmir. <button type="button" class="gz" data-g="p">E-posta adresini göster</button> <button type="button" class="gz" data-g="n">Telefonu göster</button><noscript> İletişim bilgilerini görmek için tarayıcınızda JavaScript açık olmalıdır.</noscript></p>'),
('Hangi bilgilerinizi alıyoruz?','<p>Bize yazdığınızda ya da bizi aradığınızda verdikleriniz: adınız ve soyadınız, firmanız, sektörünüz, telefonunuz ya da e-posta adresiniz ve mesajınız. Mesajınıza çalışanlarınızın ya da müşterilerinizin kişisel bilgilerini yazmamanızı rica ederiz.</p>'),
('Ne için kullanıyoruz?','<p>Sorunuzu yanıtlamak, firmanıza göre sektör raporunu hazırlamak, görüşme ayarlamak ve isterseniz teklif sunmak için. Bilgilerinizi satmayız, toplu tanıtım mesajı göndermek için kullanmayız.</p>'),
('Nasıl topluyoruz, hukuki sebebi ne?','<p>Bilgileriniz e-posta ve telefon yoluyla, siz bize ulaştığınızda elde edilir. Sitedeki form bilgilerinizi kaydetmez, yalnızca kendi e-posta uygulamanızda bir mesaj hazırlar. Mesaj, siz gönderince bize ulaşır.</p><p>İşlemenin hukuki sebebi, 6698 sayılı Kanun’un 5. maddesinin 2. fıkrasındaki iki şarttır: bir sözleşmenin kurulması ya da ifasıyla doğrudan doğruya ilgili olması (c bendi) ve temel hak ve özgürlüklerinize zarar vermemek kaydıyla meşru menfaatimiz için zorunlu olması (f bendi).</p>'),
('Kimlere aktarılıyor?','<p>E-postanızın bize ulaşması ve saklanması için kullandığımız e-posta hizmetlerine (Cloudflare ve Google). Bu hizmetlerin sunucuları yurt dışında olabilir. Bunun dışında yalnızca kanunen yetkili bir kurum isterse aktarılır.</p>'),
('Ne kadar saklıyoruz?','<p>Yukarıdaki amaç sürdüğü sürece. Amaç ortadan kalktığında ya da siz istediğinizde sileriz. Kanunun saklamamızı zorunlu tuttuğu kayıtlar bunun dışındadır.</p>'),
('Site ziyaretinizi izliyor muyuz?','<p>Hangi sayfanın kaç kez açıldığını GoatCounter adlı araçla sayıyoruz. Bu araç çerez kullanmaz, sizi başka sitelerde takip etmez.</p>'),
('Haklarınız neler?','<p>Kanun’un 11. maddesine göre bilgilerinizin işlenip işlenmediğini öğrenebilir, bilgi isteyebilir, amacına uygun kullanılıp kullanılmadığını ve kimlere aktarıldığını sorabilir, düzeltilmesini ya da silinmesini isteyebilir, bu işlemlerin aktarılan kişilere bildirilmesini talep edebilir, yalnızca otomatik analizle aleyhinize çıkan bir sonuca itiraz edebilir ve kanuna aykırı işleme yüzünden zarara uğrarsanız zararınızın giderilmesini isteyebilirsiniz.</p><p>Bunun için e-posta göndermeniz yeterli: <button type="button" class="gz" data-g="p">E-posta adresini göster</button>. En geç otuz gün içinde yanıtlarız.</p>')]
sayfa('kisisel-veriler.html','Kişisel Verileriniz: Aydınlatma Metni · Özdevin','Özdevin’e yazdığınızda hangi bilgilerinizi aldığımız, ne için kullandığımız, kimlere aktardığımız ve haklarınız. 6698 sayılı Kanun kapsamında aydınlatma metni.',f'''
<section class="sayfa"><div class="wrap"><h1>Kişisel verileriniz</h1><p>6698 sayılı Kişisel Verilerin Korunması Kanunu’nun 10. maddesi kapsamında aydınlatma metni. Bize yazdığınızda bilgilerinize ne olduğunu burada bulursunuz.</p></div></section>
<section><div class="wrap"><div class="kv">{"".join(f"<div><h2>{E(a)}</h2><div>{b}</div></div>" for a,b in KV)}</div><p class="imza">Son güncelleme: <time datetime="2026-12-28">28 Aralık 2026</time></p></div></section>
''')

# ---------------- mevzuat
B0=BELGE[0]
kay=lambda b:f'<p class="vk">Kaynak: <a href="{E(b[10])}" target="_blank" rel="noopener">{E(b[2])}, {E(b[1])}</a></p>'
mb=''.join(f'''<article class="card belge" id="{b[0]}"><p class="bt"><span class="{"zor" if b[6]=="Bağlayıcı" else ""}">{E(b[6])}</span>{E(b[2])} · <time datetime="{b[3]}">{E(b[4])}</time></p><h3>{E(b[1])}</h3><div><div><h4>Ne diyor?</h4><ul class="liste">{li(b[8])}</ul></div><div><h4>İşletmede karşılığı</h4><p>{E(b[9])}</p><h4>Kimi ilgilendirir?</h4><p>{E(b[7])}.</p>{kay(b)}</div></div></article>''' for b in BELGE[1:])
sayfa(MEVZUAT,'Yapay Zekâ Mevzuatı: Türkiye’de Kanun ve KVKK Rehberleri · Özdevin','Türkiye’de iş yerinde yapay zekâ kullanmanın kuralları: KVKK’nın 2026 rehberi, gölge yapay zekâ, yurt dışına veri aktarımı, 6698 sayılı Kanun. Ne diyor, bağlayıcı mı, işletmeniz ne yapmalı?',f'''
<section class="sayfa"><div class="wrap"><h1>İşinizde yapay zekâ kullanmanın kuralları</h1><p>Türkiye’deki kanun, genelge ve KVKK rehberlerini okuduk, bir işletme sahibinin işine yarayacak kısmını sade dille yazdık. Yeni belge yayımlandıkça ekliyoruz.</p><p class="kontrol">Son kontrol: <time datetime="{KONTROL[0]}">{KONTROL[1]}</time></p></div></section>
<section><div class="wrap"><div class="head"><h2>Bugünkü durum</h2></div><div class="depler uc">{"".join(f'<div class="card"><h3>{E(a)}</h3><p>{E(b)}</p><a class="ok" href="#{c}">{E(d)} →</a></div>' for a,b,c,d in OZET)}</div></div></section>
<section class="sik" id="{B0[0]}"><div class="wrap"><article class="vaka mv"><header><div><p class="vt">KVKK rehberi · <time datetime="{B0[3]}">{B0[4]}</time></p><h2>{E(B0[1])}</h2></div><p class="mvo">Çalışanlarınız yapay zekâyı siz bilmeden kullanıyor olabilir. Rehber buna “gölge yapay zekâ” diyor ve kuralını koymayı öneriyor.</p></header>
<div class="mvi"><h3>Kontrolsüz kullanımın altı riski</h3><dl class="risk">{"".join(f"<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>" for a,b in RISK)}</dl>
<h3>Herkese açık bir araca ne yazılır, ne yazılmaz?</h3><p>Rehberdeki örnekleri sanayi işletmelerine uyarladık.</p><div class="yy"><div><h4>Yazılabilir</h4><ul class="liste">{li(OLUR)}</ul><p>İçinde kişisel veri ve ticari sır yoksa.</p></div><div class="hayir"><h4>Yazılmamalı</h4><ul class="liste">{li(OLMAZ)}</ul><p>Sağlık, finans ve hukuk bilgisinde daha da dikkatli olun.</p></div></div>
<h3>İşletmenizde beş adımda nasıl uygulanır?</h3><p>Rehberin önerilerini adım adım uygulanabilecek bir sıraya koyduk.</p><ol class="mva">{"".join(f"<li><b>{E(a)}</b> {E(b)}</li>" for a,b in ADIM)}</ol>{kay(B0)}</div></article></div></section>
<section class="dark" id="liste"><div class="wrap"><div class="head"><h2>Belgeler tek tabloda</h2><p>Kanun bağlayıcıdır, rehberler yol gösterir.</p></div><p class="kaydir" aria-hidden="true">Tabloyu yana kaydırın →</p><div class="tablo" tabindex="0" role="region" aria-label="Mevzuat tablosu"><table><thead><tr><th scope="col">Belge</th><th scope="col">Yayımlayan</th><th scope="col">Tarih</th><th scope="col">Bağlayıcı mı?</th><th scope="col">Kimi ilgilendirir?</th></tr></thead><tbody>{"".join(f'<tr><th scope="row"><a href="#{b[0]}">{E(b[1])}</a></th><td>{E(b[2])}</td><td>{E(b[4])}</td><td>{E(b[6])}</td><td>{E(b[7])}</td></tr>' for b in BELGE)}</tbody></table></div></div></section>
<section><div class="wrap"><div class="head"><h2>Diğer belgeler ne diyor?</h2></div><div class="belgeler">{mb}</div></div></section>
<section class="sik"><div class="wrap"><div class="head"><h2>Sık sorulan sorular</h2></div>{faq(MSSS)}<p class="vson">Bilgilendirme amaçlıdır, hukuki görüş yerine geçmez.</p>{IMZA.replace(TARIH[0],KONTROL[0]).replace(TARIH[1],KONTROL[1])}</div></section>
''',ld({"@context":"https://schema.org","@graph":[{"@type":"Article","@id":U+MEVZUAT+"#makale","headline":"Türkiye’de iş yerinde yapay zekâ kullanmanın kuralları","description":"Yapay zekâ kullanan işletmeyi ilgilendiren kanun, genelge ve KVKK rehberleri.","inLanguage":"tr-TR","datePublished":"2026-12-30","dateModified":KONTROL[0],"author":{"@type":"Person","@id":U+"#bugra","name":"Buğra Günay"},"publisher":{"@type":"ProfessionalService","@id":U+"#org","name":"Özdevin","url":U},"mainEntityOfPage":U+MEVZUAT,"citation":[{"@type":"Legislation" if b[5] in ("Kanun","Genelge") else "CreativeWork","name":b[1],"datePublished":b[3],"url":b[10],"publisher":{"@type":"GovernmentOrganization","name":"Kişisel Verileri Koruma Kurumu" if b[2]=="KVKK" else b[2]}} for b in BELGE]},faqld(MSSS)]}))

# ---------------- destekler
dk=lambda d:f'''<article class="card belge dst" id="{d[0]}"><p class="bt"><span class="d-{d[3]}">{E(d[4])}</span>{E(d[2])}</p><h3>{E(d[1])}</h3><div><div class="drk"><b>{E(d[5])}</b><small>{E(d[6])}</small></div><div><h4>Ne karşılıyor?</h4><ul class="liste">{li(d[8])}</ul></div><div><h4>Kime uygun?</h4><p>{E(d[7])}.</p><h4>Nasıl başvurulur?</h4><p>{E(d[9])}</p><p class="vk"><a href="{E(d[10])}" target="_blank" rel="noopener">Resmî program sayfası</a></p></div></div></article>'''
sayfa(DSAYFA,'KOBİ’ler için Yapay Zekâ ve Dijital Dönüşüm Destekleri 2027 · Özdevin','KOSGEB YÖNDE, KOBİ Dijital Dönüşüm, TÜBİTAK 1507 ve 1711: yapay zekâ ve otomasyon yatırımı için hangi destek kime uygun, ne kadar karşılıyor, başvuru açık mı?',f'''
<section class="sayfa"><div class="wrap"><h1>Yapay zekâ ve dijital dönüşüm için KOBİ destekleri</h1><p>Otomasyon yatırımında yararlanabileceğiniz devlet destekleri: kime uygun, ne karşılıyor, başvuru açık mı?</p><p class="kontrol">Son kontrol: <time datetime="{DKONTROL[0]}">{DKONTROL[1]}</time></p></div></section>
<section><div class="wrap"><div class="head"><h2>Hangi destek size uygun?</h2></div><div class="yon4">{"".join(f'<a class="card" href="#{b}"><p>{E(a)}</p><h3>{E(c)}</h3><span>{E(d)} →</span></a>' for a,b,c,d in YON)}</div></div></section>
<section class="sik"><div class="wrap"><div class="head"><h2>Programlar</h2></div><div class="belgeler">{"".join(dk(d) for d in DESTEK)}</div></div></section>
<section class="sik"><div class="wrap"><div class="head"><h2>Sık sorulan sorular</h2></div>{faq(DSSS)}<p class="vson">Tutar ve şartlar değişebilir. Başvurudan önce resmî program sayfasını kontrol edin.</p>{IMZA.replace(TARIH[0],DKONTROL[0]).replace(TARIH[1],DKONTROL[1])}</div></section>
''',ld({"@context":"https://schema.org","@graph":[{"@type":"Article","@id":U+DSAYFA+"#makale","headline":"KOBİ’ler için yapay zekâ ve dijital dönüşüm destekleri","inLanguage":"tr-TR","datePublished":"2026-12-30","dateModified":DKONTROL[0],"author":{"@type":"Person","@id":U+"#bugra","name":"Buğra Günay"},"publisher":{"@type":"ProfessionalService","@id":U+"#org","name":"Özdevin","url":U},"mainEntityOfPage":U+DSAYFA,"about":[{"@type":"GovernmentService","name":d[1],"url":d[10],"provider":{"@type":"GovernmentOrganization","name":d[2]}} for d in DESTEK]},faqld(DSSS)]}))

# ---------------- rehber: yeniden sipariş noktası
sayfa(SIPARIS,'Yeniden Sipariş Noktası Nasıl Hesaplanır? Hesap Aracı · Özdevin','Yeniden sipariş noktası formülü, emniyet stoğu hesabı ve kendi rakamlarınızla kullanabileceğiniz hesap aracı. Örnekle ve dört adımda.',f'''
<section class="sayfa"><div class="wrap"><h1>Yeniden sipariş noktası nasıl hesaplanır?</h1><p>Yeniden sipariş noktası, stok hangi miktara indiğinde yeni sipariş verileceğini gösterir. Hesap için üç bilgi yeterlidir: günlük kullanım, gerçek tedarik süresi ve emniyet stoğu.</p></div></section>
<section id="arac"><div class="wrap"><aside class="vbag"><p><b>Formül:</b> Yeniden sipariş noktası = günlük ortalama kullanım × tedarik süresi + emniyet stoğu</p></aside>
<div class="hesap sip"><form><h2>Kendi rakamlarınızla hesaplayın</h2>
<label>Günlük ortalama kullanım (adet)<input type="number" inputmode="decimal" name="gun" min="0" step="any" value="8"></label>
<label>Günlük kullanımın standart sapması<input type="number" inputmode="decimal" name="sapma" min="0" step="any" value="3"></label>
<label>Gerçek tedarik süresi (gün)<input type="number" inputmode="decimal" name="sure" min="0" step="any" value="15"></label>
<label>Eldeki stok, müşteriye ayrılan hariç (adet)<input type="number" inputmode="decimal" name="stok" min="0" step="any" value="90"></label>
<label>Yoldaki sipariş (adet)<input type="number" inputmode="decimal" name="yol" min="0" step="any" value="60"></label></form>
<div class="sonuc" aria-live="polite"><p><b data-s="nokta">140</b> <span>yeniden sipariş noktası (adet)</span></p><p class="bugun"><span>Emniyet stoğu: <em data-s="emniyet">20</em> adet</span></p><p class="bugun"><span>Eldeki ve yoldaki toplam: <em data-s="toplam">150</em> adet</span></p><p class="bugun"><em data-s="karar">Stok yeterli.</em></p></div></div></div></section>
<section class="dark"><div class="wrap"><div class="head"><h2>10 gün ile 15 gün arasındaki fark</h2><p>Bir parçadan günde ortalama 8 adet kullanılıyor, standart sapma 3 adet. Tedarikçi 10 gün diyor, kayıtlara göre mal 15 günde geliyor.</p></div><div class="tablo dar" tabindex="0" role="region" aria-label="Örnek hesap tablosu"><table><thead><tr><td></td><th scope="col">10 güne göre</th><th scope="col">15 güne göre</th></tr></thead><tbody>{"".join(f'<tr><th scope="row">{E(a)}</th><td>{b}</td><td>{c}</td></tr>' for a,b,c in RTABLO)}</tbody></table></div><p class="tson">Sipariş 96 adette verilir ve mal 15 günde gelirse stok 12. günde biter. Üretim üç gün parça bekler.</p></div></section>
<section><div class="wrap"><div class="head" style="margin-bottom:0"><h2>Dört adımda kendi hesabınız</h2></div><ol class="mva">{"".join(f"<li><b>{E(a)}</b> {E(b)}</li>" for a,b in RADIM)}</ol></div></section>
<section class="sik"><div class="wrap"><div class="depler"><div class="card"><h3>Nereden başlanır?</h3><p>En çok kullanılan ya da eksikliği üretimi durduran on parçayla. Sipariş noktası stok kartına yazılır, üç ayda bir yeni kayıtlarla güncellenir.</p></div><div class="card"><h3>Otomatikleşince ne değişir?</h3><p>Sistem, stok çıkışlarını ve mal kabul tarihlerini ERP’den okur, sipariş noktasını güncel tutar. Sınıra inen parçayı satın alma sorumlusuna sipariş taslağıyla iletir. Onay sorumluda kalır.</p></div></div></div></section>
<section class="sik"><div class="wrap"><div class="head"><h2>Sık sorulan sorular</h2></div>{faq(RSSS)}<p class="vk">Kaynaklar: {", ".join(f'<a href="{E(b)}" target="_blank" rel="noopener">{E(a)}</a>' for a,b in RKAYNAK)}. Örnekteki rakamlar Özdevin’in hesap örneğidir.</p>{IMZA.replace(TARIH[0],RTARIH[0]).replace(TARIH[1],RTARIH[1])}</div></section>
''',ld({"@context":"https://schema.org","@graph":[{"@type":"Article","@id":U+SIPARIS+"#makale","headline":"Yeniden sipariş noktası nasıl hesaplanır?","inLanguage":"tr-TR","datePublished":RTARIH[0],"dateModified":RTARIH[0],"author":{"@type":"Person","@id":U+"#bugra","name":"Buğra Günay"},"publisher":{"@type":"ProfessionalService","@id":U+"#org","name":"Özdevin","url":U},"mainEntityOfPage":U+SIPARIS,"citation":[{"@type":"CreativeWork","name":a,"url":b} for a,b in RKAYNAK]},faqld(RSSS)]}))

# eski adres
open(R+'/logo.html','w').write(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><title>Özdevin ne demek?</title><link rel="canonical" href="{U}ozdevin.html"><meta http-equiv="refresh" content="0;url=ozdevin.html#logo"></head><body><a href="ozdevin.html#logo">Bu sayfa taşındı</a></body></html>\n')
bugun=datetime.date.today().isoformat()
open(R+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{U}{p}</loc><lastmod>{bugun}</lastmod></url>\n' for p in ['']+[h for h,_ in NAV]+[h for h,_ in ALT]+[DSAYFA,MEVZUAT,SIPARIS,'ozdevin.html','iletisim.html','kisisel-veriler.html'])+'</urlset>\n')
l=open(R+'/llms.txt').read();i=l.index('## Sayfalar');j=l.index('## İletişim')
open(R+'/llms.txt','w').write(l[:i]+f'''## Sayfalar
- [Ana sayfa]({U}): İş ve veri döngüsü, örnek rapor, şirket haritası.
- [Hizmetler]({U}hizmetler.html): Dört hizmet, kurulan çözümler, fiyatı belirleyenler, bulut / hibrit / yerel veri seçenekleri, ilkeler.
- [Sektörler]({U}departmanlar.html): Dokuz ortak departman, sık yaşanan sorunlar, kurulabilecek çözümler, veride aranabilecek örüntüler, sektöre göre öncelikler.
'''+''.join(f"- [{SS[x[0]]['h1']}]({U}{SS[x[0]]['dosya']}): {SS[x[0]]['ozet']}\n" for x in SEKTOR)+f'''- [{IZ['h1']}]({U}{IZMIR}): {IZ['ozet']}
- [Vakalar]({U}vakalar.html): Makine, gıda ve tekstilden, kamuya açık kaynaklardan incelenen uygulama örnekleri.
- [Sorular]({U}5n1k.html): Altı soruda Özdevin ve sık sorulan sorular.
- [Ekip]({U}ekip.html): Kurucu Buğra Günay ve on bir yapay zekâ ajanı (Pusula, İz, Dürbün, Terazi, Pergel, Köprü, Mercek, Örs, Kalkan, Fener, Kalem): görevleri ve yetkinlikleri. Örüntüyü Terazi arar, Örs sınar, Fener izler, Kalem yol haritasına çevirir.
- [KOBİ yapay zekâ destekleri]({U}{DSAYFA}): KOSGEB YÖNDE, KOBİ Dijital Dönüşüm, TÜBİTAK 1507 ve 1711: kime uygun, ne karşılıyor, başvuru açık mı. Son kontrol {DKONTROL[1]}.
- [Yapay zekâ mevzuatı]({U}{MEVZUAT}): Türkiye’de yapay zekâ kullanan işletmeyi ilgilendiren kanun, genelge ve KVKK rehberleri: ne diyor, bağlayıcı mı, işletmede karşılığı ne. Son kontrol {KONTROL[1]}.
- [Yeniden sipariş noktası nasıl hesaplanır?]({U}{SIPARIS}): Formül, hesap aracı, örnek ve dört adımda uygulama.
- [Özdevin ne demek?]({U}ozdevin.html): İsmin anlamı ve 1971’e uzanan geçmişi, logo.
- [İletişim]({U}iletisim.html)
- [Kişisel verileriniz]({U}kisisel-veriler.html): KVKK aydınlatma metni.

'''+l[j:])
import glob
for f in glob.glob(R+'/*.html')+glob.glob(R+'/js/site.js')+[R+'/llms.txt',R+'/sitemap.xml']:
    x=open(f).read();b=re.search(r'mailto:[\w.]+@|[\w.]+@ozdevin|\b(?:\+?90)?0?5\d\d[ .-]?\d{3}[ .-]?\d\d[ .-]?\d\d\b',re.sub(r'https?://\S+','',x))
    assert not b,f'{f}: açık iletişim bilgisi: {b.group()}'
print('tamam')
