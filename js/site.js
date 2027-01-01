/* E-posta ve numara kaynakta açık durmaz. Yalnızca gerçek bir tıklamayla çözülür. */
(function(){var d={p:[91,68,25,83,65,86,18,66,90,76,79,85,66,80,111,89,91,67,93],n:[25,7,15,15,22,4,8,26,3,15,26]};
window.OZG=function(k){var t=d[k].map(function(c,i){return String.fromCharCode(c^(41+i*7%23))}).reverse().join(''),a=document.createElement('a');a.rel='nofollow';a.href=k==='p'?'mail'+'to:'+t:'te'+'l:+9'+t;a.textContent=k==='p'?t:t.replace(/^(.{4})(.{3})(.{2})(.{2})$/,'$1 $2 $3 $4');return a};
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.gz');if(!b||!e.isTrusted)return;var a=OZG(b.dataset.g);b.replaceWith(a);a.focus();try{goatcounter.count({path:b.dataset.g==='p'?'eposta-goster':'telefon-goster',title:'İletişim bilgisi',event:true})}catch(x){}})})();
(function(){
document.documentElement.classList.add('js');
var $=function(s,k){return (k||document).querySelector(s)},$$=function(s,k){return [].slice.call((k||document).querySelectorAll(s))};
var az=matchMedia('(prefers-reduced-motion: reduce)').matches;
function say(p,t){if(window.goatcounter&&goatcounter.count)goatcounter.count({path:p,title:t,event:true})}
function bas(list,el){list.forEach(function(b){b.setAttribute('aria-pressed',String(b===el))})}
$('#y').textContent=new Date().getFullYear();
var m=$('.menu'),n=$('header nav');
m.addEventListener('click',function(){var a=n.classList.toggle('acik');m.setAttribute('aria-expanded',String(a));m.textContent=a?'Kapat':'Menü'});

/* ---- 3D sahneler ---- */
var hk=$('.harita:not(.kadro)'),sk=$('.simge');
var MOD={bugun:'Turuncu kutular bekleyen işleri gösterir. İşler departmanlar arasında birikir, nedeni kayda geçmez.',ozdevin:'İşler beklemeden ilerler. Her geçiş kayda alınır, örüntü bu kayıtlarda aranır.'};
if(hk){
  var kutu=hk.closest('[data-harita]'),tip=kutu.dataset.harita,api=null,secili=null,dugme=$$('[data-mod]',kutu),yazi=$('.durum p',kutu),elle=false;
  var mod=function(v){bas(dugme,dugme.filter(function(b){return b.dataset.mod===v})[0]);yazi.textContent=MOD[v];if(api)api.mode(v)};
  dugme.forEach(function(b){b.addEventListener('click',function(){elle=true;mod(b.dataset.mod);say('harita-'+b.dataset.mod,'Harita: '+b.textContent)})});
  var sec=function(id,kaydir){
    if(tip==='giris'){location.href='departmanlar.html#'+id;return}
    secili=id;$$('.panel article',kutu).forEach(function(a){a.hidden=a.dataset.id!==id});
    $$('.et',hk).forEach(function(l){l.setAttribute('aria-pressed',String(l.dataset.dept===id))});if(api)api.select(id);
    history.replaceState(null,'','#'+id);
    if(kaydir&&innerWidth<=980)$('.panel',kutu).scrollIntoView({behavior:az?'auto':'smooth',block:'start'});
  };
  if(tip==='tam'){
    var ilk=location.hash.slice(1);if(!$('.panel article[data-id="'+ilk+'"]'))ilk='satis';
    var cip=$$('.cipler button',kutu),ned=$('.neden',kutu),varsayilan=ned.textContent,odak=[],SD=JSON.parse($('#sd').textContent);
    /* Kartı seçili sektörün metniyle doldurur; ortak metin ilk hâlinden geri gelir. */
    var ORS=JSON.parse($('#ors').textContent),ark=$$('.panel article',kutu),ortak=ark.map(function(a){return a.innerHTML});
    var el=function(t,x){var e=document.createElement(t);e.textContent=x;return e};
    var doldur=function(s,ad){ark.forEach(function(a,i){a.innerHTML=ortak[i];if(!s)return;var v=SD[s][a.dataset.id];$('.sk',a).textContent=ad;$('.cumle',a).textContent=v[0];
      var dl=$('dl',a);dl.replaceChildren();v[1].forEach(function(p){dl.append(el('dt',p[0]),el('dd',p[1]))});
      var ul=$('ul',a);ul.replaceChildren();v[2].forEach(function(z){ul.append(el('li',z))});$('.ara',a).textContent=ORS[s][a.dataset.id];$('.olcu',a).lastChild.textContent=' '+v[3]})};
    cip.forEach(function(b){b.addEventListener('click',function(){bas(cip,b);odak=b.dataset.odak?b.dataset.odak.split(','):[];ned.textContent=b.dataset.neden||varsayilan;doldur(b.dataset.s,b.textContent);if(api)api.focus(odak);if(odak.length)sec(odak[0])})});
    sec(ilk);addEventListener('hashchange',function(){var h=location.hash.slice(1);if($('.panel article[data-id="'+h+'"]'))sec(h)});
  }
  $$('.et',hk).forEach(function(l){l.addEventListener('click',function(e){if(tip==='tam'&&!api){e.preventDefault();sec(l.dataset.dept,true)}})});
  mod('bugun');
  import('./sahne.js?v='+window.OZV).then(function(s){
    api=s.sirketHaritasi(hk,{onSelect:function(id){sec(id,true)}});window.__sahne=api;
    if(secili)api.select(secili);if(odak&&odak.length)api.focus(odak);
    if(tip==='giris'&&!az){var sira=['bugun','ozdevin'],i=0;setInterval(function(){if(!elle&&!document.hidden){i=1-i;mod(sira[i])}},8000)}
  }).catch(function(){hk.classList.add('yok3d')});
}
if(sk)import('./sahne.js?v='+window.OZV).then(function(s){window.__sahne=s.simge(sk)}).catch(function(){sk.hidden=true});

/* ---- 5N1K küpü ---- */
var kup=$('.kup');
if(kup){
  var yuz=$$('button',kup),don=['rotateX(-14deg) rotateY(-22deg)','rotateX(-14deg) rotateY(-112deg)','rotateX(-14deg) rotateY(-202deg)','rotateX(-14deg) rotateY(68deg)','rotateX(-104deg) rotateY(0deg) rotateZ(-14deg)','rotateX(76deg) rotateY(0deg) rotateZ(14deg)'];
  var cev=$$('.cevap article'),soru=function(i,yaz){bas(yuz,yuz[i]);bas(cip2,cip2[i]);kup.style.transform=don[i];kup.classList.toggle('dik',i>3);cev.forEach(function(a,k){a.hidden=k!==i});if(yaz)history.replaceState(null,'','#'+cev[i].dataset.id)};
  var cip2=$$('.cipler button');
  yuz.concat(cip2).forEach(function(b){b.addEventListener('click',function(){soru(+b.dataset.i,true)})});
  var h0=cev.map(function(a){return a.dataset.id}).indexOf(location.hash.slice(1));soru(h0<0?0:h0);
  var sx=null,al=$('.sahne2');al.addEventListener('pointerdown',function(e){sx=e.clientX});al.addEventListener('pointerup',function(e){if(sx===null)return;var d=e.clientX-sx;sx=null;if(Math.abs(d)<40)return;var c=yuz.findIndex(function(b){return b.getAttribute('aria-pressed')==='true'});soru((c+(d<0?1:5))%6,true)});
}

/* ---- ekip ---- */
var kd=$('.kadro');
if(kd){
  var dg=$$('.dugum'),et=$$('.et',kd),det=$$('#kunye article'),kapi=null,ids=det.map(function(a){return a.dataset.id}),simdi='';
  var goster=function(id){simdi=id;dg.forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.id===id))});et.forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.ajan===id))});det.forEach(function(a){a.hidden=a.dataset.id!==id});if(kapi)kapi.select(id)};
  var ac=function(id,nereden){dur();goster(id);history.replaceState(null,'','#'+id);say('ajan-'+id,'Ekip: '+id);
    if(nereden==='sema')(innerWidth<=980?$('#kunye'):$('.ekip-sahne')).scrollIntoView({behavior:az?'auto':'smooth',block:'start'});
    else if(innerWidth<=980)$('#kunye').scrollIntoView({behavior:az?'auto':'smooth',block:'start'})};
  dg.forEach(function(b){b.addEventListener('click',function(){ac(b.dataset.id,'sema')})});
  et.forEach(function(b){b.addEventListener('click',function(){if(!kapi)ac(b.dataset.ajan)})});
  var ak=JSON.parse($('#akis').textContent),oy=$('#oynat'),yz=$('#akis-yazi'),z=null,bosta=yz.textContent;
  function dur(){if(!z)return;clearTimeout(z);z=null;if(kapi)kapi.gonder(null);oy.textContent='Akışı oynat';yz.textContent=bosta}
  function adim(i){if(i>=ak.length){dur();return}goster(ak[i][0]);if(kapi)kapi.gonder(ak[i][0],i===ak.length-1);yz.textContent=(i+1)+'/'+ak.length+'  '+ak[i][1];z=setTimeout(function(){adim(i+1)},2600)}
  oy.addEventListener('click',function(){if(z){dur();return}oy.textContent='Durdur';say('ekip-akis','Ekip akışını oynattı');adim(0)});
  var hh=location.hash.slice(1);goster(ids.indexOf(hh)<0?'kurucu':hh);
  import('./sahne.js?v='+window.OZV).then(function(s){kapi=s.kadro(kd,{onSelect:function(id){ac(id)}});window.__sahne=kapi;kapi.select(simdi)}).catch(function(){kd.classList.add('yok3d')});
}

/* ---- örnek rapor ---- */
var kg=$$('.kagit');
if(kg.length){var ob=$$('#ornek .cipler button'),og=$('#ornek-git');var os=function(id){bas(ob,ob.filter(function(b){return b.dataset.s===id})[0]);kg.forEach(function(a){a.hidden=a.dataset.s!==id});og.href='iletisim.html?sektor='+id};ob.forEach(function(b){b.addEventListener('click',function(){os(b.dataset.s);say('ornek-'+b.dataset.s,'Örnek rapor: '+b.textContent)})});os('makine')}

/* ---- ana sayfa: işin izi ---- */
var izm=$('.iz-maket');
if(izm){var ad2=$$('.ekip-ozet .iz li'),nk=$$('i',izm);var yak=function(d){ad2.forEach(function(l){l.classList.toggle('on',l.dataset.d===d)});nk.forEach(function(x){x.classList.toggle('on',x.dataset.d===d)})};
  ad2.forEach(function(l){l.addEventListener('mouseenter',function(){yak(l.dataset.d)});l.addEventListener('click',function(){yak(l.dataset.d)})});yak('2');
  /* Kendiliğinden ilerler; fare üstündeyken bekler, dokunulunca durur. */
  var kutu2=$('.ekip-ozet'),adim=1,dur=false;kutu2.addEventListener('click',function(){dur=true});
  if(!az)setInterval(function(){if(dur||!izm.classList.contains('oyna')||kutu2.matches(':hover'))return;adim=adim%4+1;yak(String(adim))},2200)}

/* ---- grafikler yalnızca ekrandayken hareket eder ---- */
if(!az&&'IntersectionObserver' in window){var go=new IntersectionObserver(function(e){e.forEach(function(x){x.target.classList.toggle('oyna',x.isIntersecting)})},{threshold:.25});
  $$('#dongu .wrap,.iz-maket,.kagitlar,.cubuk,.logo-iz,.onay,.yolcu').forEach(function(x){go.observe(x)})}

/* ---- iş yükü hesabı ---- */
var hs=$('.hesap:not(.sip)');
if(hs){var hf=$('form',hs),sy=function(n){return n.toLocaleString('tr-TR',{maximumFractionDigits:n<10?1:0})},ilk=false;
  var hsp=function(){var v=function(n){return +hf.elements[n].value},t=v('adet')*v('dk')/60,k=t*v('pay')/100;
    $$('input',hf).forEach(function(i){var o=$('output',i.parentNode);o.textContent=(i.name==='pay'?'%':'')+sy(+i.value);i.style.setProperty('--d',(i.value-i.min)/(i.max-i.min)*100+'%')});
    $('[data-h=saat]',hs).textContent=sy(t)+' saat';$('[data-h=kalan]',hs).textContent=sy(k)+' saat';$('[data-h=gun]',hs).textContent=sy(k/8)+' iş günü';$('.terazi2 i',hs).style.width=v('pay')+'%'};
  hf.addEventListener('input',function(){hsp();if(!ilk){ilk=true;say('hesap','İş yükü hesabı kullanıldı')}});hf.addEventListener('submit',function(e){e.preventDefault()});hsp()}

/* ---- yeniden sipariş noktası ---- */
var sp=$('.sip');
if(sp){var sf=$('form',sp),silk=false,yz=function(k,t){$('[data-s='+k+']',sp).textContent=t};
  var sph=function(){var eksik=false,v=function(n){var x=sf.elements[n].valueAsNumber;if(!(x>=0))eksik=true;return x},g=v('gun'),s=v('sapma'),l=v('sure'),t=v('stok')+v('yol');
    if(eksik){['nokta','emniyet','toplam'].forEach(function(k){yz(k,'–')});yz('karar','Bütün alanları doldurun.');return}
    var e=Math.ceil(1.65*s*Math.sqrt(l)-1e-9),r=Math.ceil(g*l+e-1e-9),f=function(n){return n.toLocaleString('tr-TR',{maximumFractionDigits:1})};
    yz('nokta',f(r));yz('emniyet',f(e));yz('toplam',f(t));yz('karar',t<=r?'Sipariş verin.':'Stok yeterli.')};
  sf.addEventListener('input',function(){sph();if(!silk){silk=true;say('siparis-noktasi','Sipariş noktası hesabı kullanıldı')}});sf.addEventListener('submit',function(e){e.preventDefault()});sph()}

/* ---- örnek onay kartı ---- */
var on=$('#onay');
if(on)$$('.sec button',on).forEach(function(b){b.addEventListener('click',function(){bas($$('.sec button',on),b);on.classList.add('tamam');$('.son',on).textContent=b.textContent+' seçildi. Mercek satırı tamamladı.'})});

/* ---- veri güvenliği ---- */
var vr=$('.veri');
if(vr){var vb=$$('.anahtar button',vr),va=$$('article',vr);var vs=function(k){bas(vb,vb.filter(function(b){return b.dataset.v===k})[0]);va.forEach(function(a){a.hidden=a.dataset.id!==k});vr.className='veri v-'+k};vb.forEach(function(b){b.addEventListener('click',function(){vs(b.dataset.v)})});vs('hibrit')}

/* ---- iletişim ---- */
var f=$('#f');
if(f){
  var hv=JSON.parse($('#hazir-v').textContent),hz=$('#hazir'),sl=$('[name=sektor]',f),ms=$('[name=mesaj]',f),yd=$('#yedek');
  var q=(location.search.match(/[?&]sektor=([a-z]+)/)||[])[1];if(q&&hv[q])sl.value=q;
  var ciz=function(){hz.replaceChildren.apply(hz,hv[sl.value].map(function(t){var b=document.createElement('button');b.type='button';b.textContent=t;b.setAttribute('aria-pressed',String(ms.value.indexOf(t)>-1));b.addEventListener('click',function(){var v=ms.value;if(v.indexOf(t)>-1){ms.value=v.split('\n').filter(function(x){return x.indexOf(t)<0}).join('\n')}else ms.value=(v.trim()?v.trim()+'\n':'')+t+'.';b.setAttribute('aria-pressed',String(ms.value.indexOf(t)>-1))});return b}))};
  sl.addEventListener('change',ciz);ciz();
  f.addEventListener('submit',function(e){
    e.preventDefault();var d=new FormData(f),miss=['ad','firma','iletisim'].filter(function(k){return !String(d.get(k)||'').trim()}),u=$('#uyari');
    if(miss.length){u.textContent='Adınızı, firmanızı ve size ulaşabileceğimiz bir telefon ya da e-postayı yazın.';$('[name='+miss[0]+']',f).focus();return}u.textContent='';
    var body='Ad soyad: '+d.get('ad')+'\nFirma: '+d.get('firma')+'\nSektör: '+sl.options[sl.selectedIndex].text+'\nİletişim: '+d.get('iletisim')+'\n\n'+(d.get('mesaj')||'');
    $('pre',yd).textContent=body;yd.hidden=false;say('form-gonder','Analiz formu');
    location.href=window.OZG('p').href+'?subject='+encodeURIComponent('Sektör raporu talebi · '+d.get('firma'))+'&body='+encodeURIComponent(body);
  });
  $('button',yd).addEventListener('click',function(){var b=this,ok=function(){b.textContent='Kopyalandı'},el=function(){var r=document.createRange();r.selectNodeContents($('pre',yd));var s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Seçildi, kopyalayın'};navigator.clipboard?navigator.clipboard.writeText($('pre',yd).textContent).then(ok,el):el()});
}
})();
(function(){function ac(){var d=location.hash&&document.getElementById(decodeURIComponent(location.hash.slice(1)));if(d&&d.tagName==='DETAILS'){d.open=true;d.scrollIntoView()}}addEventListener('hashchange',ac);ac()})();
