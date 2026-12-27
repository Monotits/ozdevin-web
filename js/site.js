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
var hk=$('.harita'),sk=$('.simge');
var MOD={bugun:'Turuncular bekleyen işler. Departmanların kapısında birikiyor.',ozdevin:'Aynı işler, bu kez beklemeden bir sonrakine geçiyor.'};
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
    var cip=$$('.cipler button',kutu),ned=$('.neden',kutu),varsayilan=ned.textContent,odak=[];
    cip.forEach(function(b){b.addEventListener('click',function(){bas(cip,b);odak=b.dataset.odak?b.dataset.odak.split(','):[];ned.textContent=b.dataset.neden||varsayilan;if(api)api.focus(odak);if(odak.length)sec(odak[0])})});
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
  var dg=$$('.dugum'),sc=$$('.secici button'),det=$$('.ajan-detay article'),kapi=null,ids=det.map(function(a){return a.dataset.id}),secA='';
  var sec2=function(id,kaydir){secA=id;dg.forEach(function(b){if(b.tagName==='BUTTON')b.setAttribute('aria-pressed',String(b.dataset.id===id))});sc.forEach(function(b){var o=b.dataset.id===id;b.setAttribute('aria-pressed',String(o));if(o&&kaydir!==undefined)b.parentElement.scrollTo({left:b.offsetLeft-b.parentElement.clientWidth/2+b.offsetWidth/2,behavior:az?'auto':'smooth'})});det.forEach(function(a){a.hidden=a.dataset.id!==id});if(kapi)kapi.select(id);if(kaydir!==undefined)history.replaceState(null,'','#'+id);if(kaydir)$('.tanit').scrollIntoView({behavior:az?'auto':'smooth',block:'start'})};
  dg.forEach(function(b){if(b.tagName==='BUTTON')b.addEventListener('click',function(){dur();sec2(b.dataset.id,true)})});
  sc.forEach(function(b){b.addEventListener('click',function(){sec2(b.dataset.id,false);say('ajan-'+b.dataset.id,'Ajan: '+b.textContent)})});
  var hh=location.hash.slice(1);sec2(ids.indexOf(hh)<0?'koordinator':hh);(function(b){if(b)b.parentElement.scrollLeft=b.offsetLeft-b.parentElement.clientWidth/2+b.offsetWidth/2})($('.secici [aria-pressed=true]'));
  import('./sahne.js?v='+window.OZV).then(function(s){kapi=s.kadro(kd,{onSelect:function(id){sec2(id,true);say('ajan-'+id,'Ajan: '+id)}});window.__sahne=kapi;kd.classList.add('canli');kapi.select(secA)}).catch(function(){});
  var ak=JSON.parse($('#akis').textContent),oy=$('#oynat'),yz=$('.devir p'),z=null,bosta=yz.textContent;
  function dur(){clearTimeout(z);z=null;dg.forEach(function(b){b.classList.remove('isler')});oy.textContent='Akışı oynat';yz.textContent=bosta}
  function adim(i){dg.forEach(function(b){b.classList.toggle('isler',i<ak.length&&b.dataset.id===ak[i][0])});if(i>=ak.length){dur();return}yz.textContent=(i+1)+'/'+ak.length+'  '+ak[i][1];z=setTimeout(function(){adim(i+1)},2300)}
  oy.addEventListener('click',function(){if(z){dur();return}oy.textContent='Durdur';say('ekip-akis','Ekip akışını oynattı');adim(0)});
}

/* ---- veri güvenliği ---- */
var vr=$('.veri');
if(vr){var vb=$$('.anahtar button',vr),va=$$('article',vr);var vs=function(k){bas(vb,vb.filter(function(b){return b.dataset.v===k})[0]);va.forEach(function(a){a.hidden=a.dataset.id!==k});vr.className='veri v-'+k};vb.forEach(function(b){b.addEventListener('click',function(){vs(b.dataset.v)})});vs('hibrit')}

/* ---- iletişim ---- */
var f=$('#f');
if(f){
  f.addEventListener('submit',function(e){
    e.preventDefault();var d=new FormData(f),miss=['ad','firma','iletisim'].filter(function(k){return !String(d.get(k)||'').trim()}),u=$('#uyari');
    if(miss.length){u.textContent='Adınızı, firmanızı ve size ulaşabileceğimiz bir telefon ya da e-postayı yazın.';$('[name='+miss[0]+']',f).focus();return}u.textContent='';
    var body='Ad soyad: '+d.get('ad')+'\nFirma: '+d.get('firma')+'\nSektör: '+d.get('sektor')+'\nİletişim: '+d.get('iletisim')+'\n\n'+(d.get('mesaj')||'');
    say('form-gonder','Analiz formu');
    location.href='mailto:info@ozdevin.com.tr?subject='+encodeURIComponent('Sektör analizi talebi · '+d.get('firma'))+'&body='+encodeURIComponent(body);
  });
  /* Numara kaynak kodda düz metin olarak durmaz; yalnızca tıklanınca birleşir. */
  var k=[[55,48],[49,56],[52,49,56],[53,48,54],[48]];
  $('#telbtn').addEventListener('click',function(){var no=k.map(function(p){return String.fromCharCode.apply(null,p)}).reverse().join(''),a=document.createElement('a');a.href='tel:+9'+no;a.textContent=no.replace(/^(\d{4})(\d{3})(\d{2})(\d{2})$/,'$1 $2 $3 $4');$('#tel').replaceChildren(a)},{once:true});
}
})();
