'use strict';
const $=i=>document.getElementById(i),can=$('c'),ctx=can.getContext('2d'),article=$('a');
const pairs=Object.entries,keys=Object.keys,unique=a=>[...new Set(a)],esc=x=>String(x??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const fold=s=>s.toLocaleLowerCase('tr').normalize('NFD').replace(/[\u0300-\u036f\u0640\u064b-\u065f\u0670\u06d6-\u06ed'’‘.]/g,'').replaceAll('ı','i');
const chip=(id,txt,hot=false)=>'<a class="chip '+(hot?'hot':'')+'" href="#'+esc(id)+'">'+esc(txt)+'</a> ';
const ln=(i,txt,small='')=>'<a class="line" href="#'+esc(i)+'"><span><small>'+esc(small)+'</small>'+esc(txt)+'</span><b>›</b></a>';
const p=s=>s?'<p>'+esc(s)+'</p>':'',detail=(t,b,open=false)=>b?'<details '+(open?'open':'')+'><summary>'+esc(t)+'</summary>'+b+'</details>':'',title=(t,h)=>'<div class="over">'+esc(t)+'</div><h1>'+esc(h)+'</h1>',note=t=>'<div class="call">'+t+'</div>';
const ext=(s,t)=>/^https?:\/\//i.test(s||'')?'<a target="_blank" rel="noopener noreferrer" href="'+esc(s)+'">'+esc(t)+' ↗︎</a>':esc(t);
const small=t=>'<p class="small">'+esc(t)+'</p>',sec=(obj,fn)=>pairs(obj).map(([i,r])=>fn(i,r)).join(''),opt=(i,s)=>'<option value="'+esc(i)+'">'+esc(s)+'</option>';
const status={ayakta:'Destek var',gosterilemedi:'Gösterilemedi',curudu:'Çürüdü',dusuk:'düşük',orta:'orta',yuksek:'yüksek',bilinmiyor:'bilinmiyor',olculmus:'Güncel konum ölçülmüş',kaynakta:'Kaynakta anılan yer',yaklasik:'Yaklaşık konum',temsili:'Temsilî konum',donem:'Dönem',olay:'Olay',muhatap:'Muhatap'};
const tr=k=>status[k]||k, rule='<div class="rule"></div>';
let D,M,V,Y,search=[],selected=[],region='hicaz',route='',tribe=false,W,H,scale,cx,cy,markers=[],page,code,mode='all',mapImage='',byPlace={},byPerson={},byEvent={},byRoot={};
const imgs={},ref=k=>V.adi[k.split(':')[0]].tr+' '+k.split(':')[1],aylinks=a=>unique(a).map(k=>chip('a/'+k,ref(k))).join(''),locations=ids=>unique(ids).map(i=>chip('y/'+i,'⌖ '+Y[i].ad)).join('');
const names={hicaz:'Hicaz ve çevresi',mekke:'Mekke',medine:'Medine',taif:'Tâif',bedir:'Bedir',cirane:'Ci‘râne',hudeybiye:'Hudeybiye'};
const span=q=>ref(q.ay[0])+(q.ay.length>1?'–'+q.ay.at(-1).split(':')[1]:'');
function pos(y){
 if(y.grup!=='hicaz'&&y.x!=null)return [y.x,y.z];
 return [(y.lon-29)*.87965*110600,(37-y.lat)*110600];
}
function bounds(i){let b=M.harita[i];return i==='hicaz'?[0,0,13.3*.87965*110600,17.2*110600]:[b.x0,b.z0,b.w,b.h]}
const dist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]),screen=([x,z])=>[W/2+(x-cx)*scale,H/2+(z-cy)*scale];
function resize(){
 if($('map').hidden)return;
 let r=can.getBoundingClientRect(),f=Math.min(2,devicePixelRatio||1);W=r.width;H=r.height;can.width=W*f;can.height=H*f;ctx.setTransform(f,0,0,f,0,0);if(M)fit();
}
function fit(){
 $('bolge').value=region;$('yol').value=route;$('kabile').hidden=region!=='mekke';
 let area=region==='hicaz'?'hicaz':region+'-bolge',[x,z,w,h]=bounds(area);
 let pp=selected.map(i=>Y[i]).filter(y=>y&&y.grup===region&&y.x!==null).map(pos);
 if(route)pp=M.yol[route].pts.map(([lat,lon])=>pos({lat,lon}));
 if(!pp.length&&region==='hicaz'&&page!=='bolge')pp=['hicr','mekke','medyen','medine'].map(i=>pos(Y[i]));
 if(pp.length){
  const xs=pp.map(a=>a[0]),ys=pp.map(a=>a[1]);
  cx=(Math.min(...xs)+Math.max(...xs))/2;cy=(Math.min(...ys)+Math.max(...ys))/2;
  let min=region==='hicaz'?340000:region==='mekke'?1050:2600;
  scale=Math.min((W-100)/Math.max(min,Math.max(...xs)-Math.min(...xs)),(H-155)/Math.max(min*.75,Math.max(...ys)-Math.min(...ys)));
  cy-=8/scale;
 }else{cx=x+w/2;cy=z+h/2;scale=Math.min((W-35)/w,(H-80)/h)}
 $('bolge').value=region;$('yol').value=route;$('kabile').hidden=region!=='mekke';draw();
}
function zoom(f,x=W/2,y=H/2){
 let next=Math.max(Math.min(W/bounds(mapImage)[2],H/bounds(mapImage)[3])*.72,Math.min(region==='hicaz'?.027:8,scale*f));
 cx+=(x-W/2)*(1/scale-1/next);cy+=(y-H/2)*(1/scale-1/next);scale=next;draw();
}
function draw(){
 if(!M||!scale)return;
 mapImage=region==='hicaz'?'hicaz':region+'-bolge';
 let [x,z,w,h]=bounds(mapImage);
 let mx=Math.min(w/2,W/(2*scale)),my=Math.min(h/2,H/(2*scale));
 cx=Math.min(x+w-mx,Math.max(x+mx,cx));cy=Math.min(z+h-my,Math.max(z+my,cy));
 ctx.fillStyle='#e5e5d8';ctx.fillRect(0,0,W,H);
 function layer(key){
  if(!imgs[key]){const im=imgs[key]=new Image();im.onload=draw;im.src='data:image/jpeg;base64,'+images[key]}
  let [x,z,w,h]=bounds(key),[u,v]=screen([x,z]);
  if(imgs[key].naturalWidth)ctx.drawImage(imgs[key],u,v,w*scale,h*scale);
 }
 layer(mapImage);
 if(region!=='hicaz'&&scale>.08)layer(region+'-sehir');
 ctx.fillStyle='rgba(255,246,220,.13)';ctx.fillRect(0,0,W,H);
 function path(pts,color,width,dashed=false,fill=''){
  ctx.beginPath();pts.map(screen).forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));
  ctx.setLineDash(dashed?[7,5]:[]);ctx.lineWidth=width;ctx.strokeStyle=color;ctx.stroke();ctx.setLineDash([]);
  if(fill){ctx.fillStyle=fill;ctx.fill()}
 }
 if(region==='mekke'&&tribe)for(let r of M.kabile)path(r.poly,r.renk,1.8,true,r.renk+'45');
 if(region==='hicaz'){
  for(let pts of Object.values(M.nehir))path(pts.map(([lat,lon])=>pos({lat,lon})),'#498496',1.6);
  if(route){
   let pts=M.yol[route].pts.map(([lat,lon])=>pos({lat,lon}));
   path(pts,'#fff3cd',5);path(pts,'#954621',3,true)
  }
 }
 const rect=can.getBoundingClientRect(),busy=['zoom','alt','durum',...Array.from($('ust').children).map(x=>x.id)].map(k=>$(k).getBoundingClientRect()).filter(q=>q.width).map(q=>[q.left-rect.left-3,q.top-rect.top-3,q.right-rect.left+3,q.bottom-rect.top+3]),bg='#1e3a5f',gold='#ae6210';
 const box=(x,y,w,h)=>{if(x<1||y<1||x+w>W-1||y+h>H-1||busy.some(([l,t,r,b])=>x<r&&x+w>l&&y<b&&y+h>t))return false;busy.push([x-3,y-3,x+w+3,y+h+3]);return true};
 const hi=unique([...selected,...(route?M.yol[route].durak:[])]), order=i=>hi.includes(i)?-200+hi.indexOf(i):['mekke','medine','kudus','hicr','bedir','medyen','tur','mekke.kabe','medine.mescid'].includes(i)?-1:Y[i].onem||((Y[i].ay||[]).length?2:4);
 markers=[];
 let labels=[];
 for(let i of keys(Y).filter(i=>Y[i].grup===region&&Y[i].x!==null).sort((i,j)=>order(i)-order(j))){
  let y=Y[i],[u,v]=screen(pos(y)),hit=hi.includes(i),rad=hit?8:4.6;
  if(u<-8||u>W+8||v<-8||v>H+8)continue;
  if(!hit&&!box(u-6,v-6,12,12))continue;
  if(hit)busy.push([u-9,v-9,u+9,v+9]);
  markers.push({i,u,v,rad,hit});
  let txt=i==='hicr'?'Hicr':y.ad,font=(hit?'700 15':order(i)<1?'700 14':'600 12')+'px system-ui';
  ctx.font=font;let tw=ctx.measureText(txt).width+14;
  for(let [l,t] of [[u+rad+5,v-13],[u-rad-5-tw,v-13],[u-tw/2,v-36],[u-tw/2,v+13]]){
   if(!box(l,t,tw,25))continue;
   labels.push({l,t,tw,txt,font,hit,i});break
  }
 }
 if(region==='hicaz')for(let n of M.adlar){
  let [u,v]=screen(pos(n));ctx.font='italic 15px Georgia';let tw=ctx.measureText(n.ad).width;
  if(box(u-tw/2,v-11,tw,21)){ctx.fillStyle=n.tur==='deniz'?'#f0f5f5':'#6b5033';ctx.fillText(n.ad,u-tw/2,v+4)}
 }
 for(let m of [...markers].reverse()){
  let {i,u,v,hit,rad}=m,approx=['temsili','yaklasik'].includes(Y[i].etiket);
  function dot(r,fill,line,w){ctx.beginPath();ctx.arc(u,v,r,0,2*Math.PI);ctx.fillStyle=fill;ctx.fill();ctx.lineWidth=w;ctx.strokeStyle=line;ctx.stroke()}
  if(hit)dot(rad+6,'#f8cd6888','#fff9db',1.6);
  dot(rad,hit?gold:bg,'#fffdf1',hit?2.5:1.5);if(approx)dot(rad*.47,'white','transparent',0)
 }
 for(let a of labels){
  let {l,t,tw,hit,font,txt}=a;
  ctx.font=font;ctx.fillStyle=hit?'#163450':'#fffcf0e3';ctx.beginPath();ctx.roundRect(l,t,tw,25,5);ctx.fill();
  ctx.fillStyle=hit?'#fff9df':'#18384e';ctx.fillText(txt,l+7,t+17);
 }
 can.labels=labels;let meters=10**Math.floor(Math.log10(72/scale));if(5*meters*scale<72)meters*=5;else if(2*meters*scale<72)meters*=2;
 $('olcek').textContent='≈ '+(meters>=1000?meters/1000+' km':meters+' m');
}
function hit(x,y){
 const m=markers.find(t=>dist([t.u,t.v],[x,y])<t.rad+7);
 return m?.i||can.labels?.find(a=>x>a.l&&x<a.l+a.tw&&y>a.t&&y<a.t+25)?.i;
}
let ptr=new Map(),start;
const point=e=>[e.clientX-can.getBoundingClientRect().left,e.clientY-can.getBoundingClientRect().top];
can.onpointerdown=e=>{can.setPointerCapture(e.pointerId);ptr.set(e.pointerId,point(e));start=ptr.size===1?point(e):null};
can.onpointermove=e=>{
 let [x,y]=point(e),p=ptr.get(e.pointerId);
 if(!p){can.style.cursor=hit(x,y)?'pointer':'grab';return}
 if(start&&dist(start,[x,y])>6)start=null;
 if(ptr.size===1){cx-=(x-p[0])/scale;cy-=(y-p[1])/scale;draw()}
 if(ptr.size===2){let b=[...ptr.values()].find(q=>q!==p);zoom(dist([x,y],b)/Math.max(1,dist(b,p)),(x+b[0])/2,(y+b[1])/2)}
 ptr.set(e.pointerId,[x,y]);
};
can.onpointerup=e=>{ptr.delete(e.pointerId);if(start){let id=hit(...point(e));if(id)go('y/'+id)}start=null};
can.onpointercancel=e=>{ptr.delete(e.pointerId);start=null};
can.onwheel=e=>{e.preventDefault();zoom(Math.exp(-e.deltaY*.0015),...point(e))};
can.onkeydown=e=>{let d={ArrowDown:[0,1],ArrowUp:[0,-1],ArrowRight:[1,0],ArrowLeft:[-1,0]}[e.key];if(d){e.preventDefault();cx+=d[0]*70/scale;cy+=d[1]*70/scale;draw()}if('+-'.includes(e.key))zoom(e.key==='+'?1.5:.67)};
$('plus').onclick=()=>zoom(1.6);$('minus').onclick=()=>zoom(1/1.6);$('fit').onclick=fit;
$('bolge').onchange=e=>go('bolge/'+e.target.value);
$('yol').onchange=e=>go(e.target.value?'rota/'+e.target.value:'bolge/hicaz');
$('kabile').onclick=()=>{tribe=!tribe;draw();$('kabile').textContent=tribe?'Sınırları gizle':'Mahalleler';if(tribe)openSearch('kabile')};
function go(hash){if(location.hash==='#'+hash)render();else location.hash=hash}
function onMap(ids,defaultRegion='hicaz'){
 selected=unique(ids.filter(i=>Y[i]&&Y[i].x!==null));region=selected.length?Y[selected[0]].grup:defaultRegion;
 if(selected.some(i=>Y[i].grup!==region)){
  selected=unique(selected.map(i=>Y[i].grup==='hicaz'?i:Y[i].grup));region='hicaz'
 }
}
const home=()=>title('Kıssa ve siyer   /   İsrâ 59','Semûd’un devesi ve Safâ tepesi')+
 '<p class="lead">Mekkelilerin bir mucize talebiyle Sâlih’in kavmine verilen işaret arasında nasıl bir bağ var?</p>'+
 '<div class="pair"><a href="#y/hicr"><small>01 · KISSA</small>Hicr →</a><a href="#y/mekke.safa"><small>02 · SİYER</small>Safâ Tepesi →</a></div>'+
 '<div class="izlek">'+dersler()+'</div>'+p('İsrâ 59, önceki toplulukların işaretleri yalanladığını anlatırken Semûd’a verilen deveyi hatırlatır. Şuarâ 155–157’de suyun paylaşılması, uyarı ve devenin öldürülmesi anlatılır.')+
 p('İbn Abbas’a dayandırılan haberde Mekkeliler Safâ’nın altına dönüşmesini ister. Derveze ise ayetin daha genel bir uyarı olabileceğini söyler.')+
 chip('a/17:59','Ayet ve dayanakları →',true)+chip('p/017-059-059-salih','Sâlih kıssası')+chip('s/017-059-059-salih','Siyerle karşılaştır')+
 note('<b>Bağın gücü · Orta</b>'+p('Safâ adı bu ayette geçmez. Olayla kurulan bağ rivayete dayanıyor. Bu kayıttan kesin bir iniş yılı çıkarılamıyor.'))+
 '<h2>Başka bir iz sür</h2>'+ln('a/28:23','Mûsâ’nın Medyen’e gelişi','Kasas 23')+ln('a/11:29','Nûh ve dışlanan inananlar','Hûd 29 · En‘âm 52')+ln('a/2:127','İbrâhim ve İsmâil’in yükselttiği temeller','Bakara 127')+ln('rota/hicret','Hicret yolunu incele','Temsilî güzergâh');
function bagYerleri(ids){
 let es=unique(ids.map(k=>D.b[k].olay_id).filter(Boolean));
 let ys=unique(es.flatMap(i=>byEvent[i]||[]));
 return ys.length?detail('Siyer iddialarının geçtiği yerler',small('Bu işaretler yalnızca karşılaştırılan olayın yeridir. Gösterilemeyen iddialar da listelenir.')+ids.map(i=>{let b=D.b[i];return b.olay_id&&byEvent[b.olay_id]?small(D.olay[b.olay_id].ad+' · '+tr(b.sonuc)) + locations(byEvent[b.olay_id]):''}).join('')):''
}
const codeLink=(i,r)=>ln('p/'+i,D.ad[r.peygamber]+' · '+span(r),r.sahne);
const olayLink=i=>ln('o/'+i,D.olay[i].ad,date(D.olay[i]));
const date=r=>r.en_erken===r.en_gec?r.en_erken:r.en_erken+'–'+r.en_gec;
function kisi(i){
 let rows=byPerson[i],ys=unique(rows.flatMap(k=>D.ps[k].ay.flatMap(k=>byPlace[k]||[])));
 onMap(ys);
 return title('Kıssa dizini · '+rows.length+' bölüm',D.ad[i])+(i==='musa'?dersLink(23,'28'):i==='yusuf'?dersLink(4):'')+locations(ys)+(!ys.length?small('Bu kıssa için doğrudan yer işareti eklenmedi. Olay iddialarını ilgili pasajda inceleyebilirsiniz.'):'')+
 '<select id="sirala" aria-label="Pasaj sıralaması">'+opt('mushaf','Mushaf sırası')+opt('nuzul_misir','Mısır nüzûl listesi')+opt('noldeke','Nöldeke sırası')+'</select><div id="pasajlar">'+pasajlar(i,'mushaf')+'</div>';
}
function pasajlar(i,sort){
 let num=r=>V.adi[D.ps[r].ay[0].split(':')[0]].tertip[sort];
 return [...byPerson[i]].sort((a,b)=>num(a)-num(b)||a.localeCompare(b)).map(k=>ln('p/'+k,span(D.ps[k])+' · '+D.ps[k].sahne,'Sûre sırası '+num(k))).join('');
}
function bag(i){
 let b=D.b[i],tan=(s,etiket)=>s.split(';').filter(Boolean).map(t=>{
  let r=D.tanik[t],k=D.kaynak[r.kaynak_id];
  return small(etiket+' · '+t)+'<b>'+ext(k.adres,k.ad)+'</b> · '+esc(r.yer)+p(r.turkce)
 }).join('');
 return detail(tr(b.duzey)+' · '+b.kapsam+' · '+tr(b.sonuc)+' / '+tr(b.guven),
 small(i+' · Sınanan iddia')+p(b.iddia)+note(p(b.gerekce))+(b.olay_id?olayLink(b.olay_id):'')+
 (b.rakip_aciklama?small('Alternatif açıklama')+p(b.rakip_aciklama):'')+
 detail('Dayanak ve itirazlar',tan(b.taniklar,'Dayanak')+tan(b.karsi_taniklar,'Karşı görüş'))+small(b.yanlis_olur));
}
function donem(i){
 const r=D.ps[i],t=D.tarih[r.birim_id];
 const bb=keys(D.b).filter(k=>D.b[k].pasaj_id===i&&D.b[k].olay_id);
 const es=unique(bb.map(k=>D.b[k].olay_id));
 const ok=es.filter(e=>bb.some(k=>D.b[k].olay_id===e&&D.b[k].sonuc==='ayakta'));
 const zaman=keys(D.olay).filter(e=>!es.includes(e)&&+D.olay[e].en_erken<=+t.en_gec&&+D.olay[e].en_gec>=+t.en_erken)
  .sort((a,b)=>D.olay[a].en_erken-D.olay[b].en_erken);
 const ys=unique(ok.flatMap(e=>byEvent[e]||[]));
 onMap(ys);
 let out=title('Kıssa ve siyer · '+D.ad[r.peygamber],span(r))+p(r.sahne)+chip('p/'+i,'Kıssa dosyasına dön')+
 note('<b>Önerilen iniş aralığı · '+esc(date(t))+'</b>'+p(t.gerekce)+small('Tarih güveni · '+tr(t.guven)+' · '+t.tarih_id));
 out+=ys.length?small('Haritada yalnız desteği bulunan olayların kayıtlı yerleri seçili. Bu işaretler ayetin indiği yeri göstermez.')+locations(ys):small('Bu pasaj için hem desteği hem de konum kaydı bulunan bir siyer olayı yok.');
 out+='<h2>Sınanan olaylar</h2>';
 if(!es.length)out+=p('Kaydedilmiş bir özel olay iddiası yok.');
 for(let e of es){
  out+=olayLink(e)+bb.filter(k=>D.b[k].olay_id===e).map(bag).join('');
 }
 out+='<h2>Takvim karşılaştırması</h2>'+small('Yalnızca tarih aralıkları kesişen diğer olaylar. Aynı yılda gerçekleşme, olayın ayetten önce gelmesi veya nedensellik bu listeden çıkarılamaz.')+
 detail(zaman.length+' olayı incele',zaman.map(olayLink).join(''),true);
 return out;
}

function pasaj(i){
 let r=D.ps[i],t=D.tarih[r.birim_id],ys=unique(r.ay.flatMap(k=>byPlace[k]||[])),bb=keys(D.b).filter(k=>D.b[k].pasaj_id===i),es=unique(bb.map(k=>D.b[k].olay_id).filter(Boolean));
 onMap(ys);
 return title(D.ad[r.peygamber]+' · Kıssa',span(r))+(i===konular[12].pasaj?dersLink(4):i===konular[28].pasaj?dersLink(3,'28'):i==='028-047-051-musa'?dersLink(47,'28'):i==='028-076-082-musa'?dersLink(76,'28'):'')+dosyaDurum(i,bb)+chip('s/'+i,'Siyerle karşılaştır',true)+chip('k/'+r.peygamber,'Tüm bölümler')+'<h2>'+esc(r.sahne)+'</h2>'+p(r.cerceve)+locations(ys)+
 (t?detail('İniş aralığı · '+date(t)+' / '+tr(t.guven),p(t.gerekce)+small('Bu aralık vahiy dönemi için önerilmiştir. Kıssanın olay tarihi değildir.')):'')+
 detail('Pasajdaki ayetler · '+r.ay.length,aylinks(r.ay),r.ay.length<12)+
 '<h2>Kıssa ve siyer bağları</h2>'+bagYerleri(bb)+small('Başlıktaki sonuç her iddianın kendi değerlendirmesidir. Tarih ayrı incelenir.')+bb.sort((a,b)=>(D.b[b].duzey==='olay')-(D.b[a].duzey==='olay')).map(bag).join('')+
 (es.length?'<h2>İddialarda geçen olaylar</h2>'+es.map(olayLink).join(''):'');
}
function olay(i){
 let r=D.olay[i],ys=byEvent[i]||[],b=pairs(D.b).filter(([k,x])=>x.olay_id===i),ps=unique(b.map(([k,x])=>x.pasaj_id));
 onMap(ys);
 return title('Siyer · '+date(r),r.ad)+small('Olayın tarihine güven · '+tr(r.guven))+p(r.anlatim)+locations(ys)+
 (D.konum[i]?note(p(D.konum[i])):'')+(i==='O-kissa-istegi'?dersLink(3):'')+
 detail('Kaynaklar',r.kaynaklar.split(';').map(k=>D.kaynak[k]?'<p>'+ext(D.kaynak[k].adres,D.kaynak[k].ad)+'</p>':'').join(''))+
 (ps.length?'<h2>İlişkilendirilen kıssalar</h2>'+small('Gösterilemeyen ve çürütülen iddialar da listede tutulur.')+ps.map(k=>codeLink(k,D.ps[k])).join('')+b.map(([k])=>bag(k)).join(''):small('Bu olay kimliğine bağlanmış kıssa iddiası yok.'))
}
function fis(i){
 const rows=D.siyer[i]||[];
 return detail('Siyer dosyası · '+i+' · '+rows.length+' okuma',small('Olay başlığı altında farklı ayetler bulunabilir. Aynı kişiden gelen nakiller ayrı tanık sayılmaz.')+rows.map(r=>'<b>'+esc(D.eser[r.eser].ad)+' · '+esc(r.yer)+'</b>'+small([D.eser[r.eser].yazar,r.kok].filter(Boolean).join(' / '))+p(r.ne)+small(r.ayrilik)).join(''));
}
const placeList=reg=>pairs(Y).filter(([i,x])=>x.grup===reg).sort((a,b)=>a[1].ad.localeCompare(b[1].ad,'tr')).map(([i,y])=>ln('y/'+i,y.ad,y.x===null?'Konum yok':tr(y.etiket))).join('');
function yer(i){
 let r=Y[i],n=r.grup;
 onMap([i],n);
 return title(names[n]+' · '+(r.x===null?'Konumu bilinmiyor':tr(r.etiket)),r.ad)+
 (M.bolge[i]?chip('bolge/'+i,'Yerel haritayı aç →',true):'')+
 (n!=='hicaz'?chip('bolge/'+n,names[n]+' geneli')+chip('y/'+n,'Bölgesel görünüm'):'')+
 (r.yorum?note(p(r.yorum)):'')+
 (r.ay?.length?'<h3>Ayet bağlantıları</h3>'+aylinks(r.ay):'')+
 (r.olay?.length?'<h3>Siyer olayları</h3>'+r.olay.map(i=>olayLink(i)+(D.konum[i]?small(D.konum[i]):'')).join(''):'')+
 (i==='hicr'?ln('p/017-059-059-salih','Sâlih ve Safâ talebi','İsrâ 59')+ln('y/mekke.safa','Safâ Tepesi’ne geç','Mekke'):'')+
 (i==='mekke.safa'?ln('y/hicr','Hicr’e geç','Semûd'):'')+
 '<h3>Mekke 600+ kaydı</h3>'+p(r.bilgi||M.bolge[i]?.alt)+p(r.ek)+small(r.kaynak)+
 (r.lat?small('Güncel harita referansı · '+r.lat+'° K, '+r.lon+'° D'):'')+
 (i==='medyen'?dersLink(23,'28'):i==='tur'?dersLink(29,'28'):'')+
 (r.ekOlay?detail('Ek siyer olayları · '+r.ekOlay.length,r.ekOlay.map(ekSatir).join('')):'')+
 (r.fis||[]).map(fis).join('')+detail('Aynı haritadaki diğer yerler',placeList(n));
}
function rota(i){
 let r=M.yol[i];region='hicaz';route=i;selected=[];
 return title('Güzergâh · Mekke 600+',r.ad)+note(p('Çizgi, arazi ve seçilmiş ara noktalar üzerinden üretilmiş bir modeldir. Tarihî yürüyüş izinin kesin tespiti değildir.'))+
 small('Model uzunluğu · '+r.km+' km')+(i==='hicret'?olayLink('O-hicret')+aylinks(['9:40'])+locations(['mekke.sevrmagara','medine.kuba']):'')+
 '<h2>Hattaki adlandırılmış duraklar</h2>'+r.durak.map(k=>ln('y/'+k,Y[k].ad)).join('')+chip('bolge/hicaz','Güzergâhı kapat');
}
function vahiy(k){
 let d=V.ayet[k],s=+k.split(':')[0],r=V.adi[s];
 let stat=V.sira.map(t=>{let i=t.dizi.indexOf(s);return i<0?'':small(t.ad+' · '+(i+1)+' / '+t.dizi.length)}).join('');
 return '<h2>Vahiy dizini</h2>'+small('Cüz '+d.c+' · Sayfa '+d.p+' · '+r.tur+' sûre. Atıflar ve eşleşmeler ayrı araştırma gerektirir.')+
 detail('Sûrenin sıralamalardaki yeri',small('Farklı tertipler ayrı bir tarih oyu olarak kullanılmaz.')+stat)+
 detail('Hadis bağlantıları · '+d.h.length,d.h.map(i=>'<p>'+ext(V.hadis[i].url,'HadeethEnc '+i+' · '+V.hadis[i].ad)+'</p>').join(''))+
 detail('Ortak ifade · '+d.o.length,d.o.map(([q,aa])=>'<div dir="rtl">'+esc(q)+'</div>'+aylinks(aa)).join(''))+
 detail('Konu dizini · '+d.t.length,d.t.map(i=>{let t=V.konu[i];return detail(t.ad+' · '+t.ayetler.length,aylinks(t.ayetler))}).join(''))+
 detail('Kelime kökleri',d.r.map(t=>chip('kok/'+encodeURIComponent(t),t+' · '+byRoot[t].length)).join(''))+
 detail('Metin karşılaştırmaları · '+d.m.length,d.m.map(i=>'<p>'+ext('https://corpuscoranicum.de/de/intertexts/'+i,V.cc[i].baslik)+small([V.cc[i].dil,V.cc[i].tarih,V.cc[i].madde_yazari].filter(Boolean).join(' · '))+'</p>').join(''))+
 detail('Yayın adayları · '+d.y.length,d.y.length?small('Vahiy, Crossref başlık ve özetlerinde ayet numarası aradı. Bir eşleşme makalenin ayetle gerçekten ilgili olduğunu garanti etmez.')+d.y.map(i=>{let x=V.yayin[i];return '<div>'+ext(x.url,x.title)+small([x.authors,x.year].filter(Boolean).join(' · '))+'</div>'}).join(''):'')+
 detail('Tarih ve esbâb taraması · '+d.tarih.length+' eser',d.tarih.length?small('Tarih, esbâb ve nesih eserlerinde bilgisayarın saptadığı alıntılar. Sayfa bilgisi OpenITI baskısına aittir. Bağlamı ve atfı ayrıca kontrol edin.')+d.tarih.map(([i,n,rows])=>{
  let t=V.kitap[i];return detail(t.ad+' · '+n,small(t.muellif+' · '+t.ref)+p('Cilt / sayfa · '+unique(rows.map(([c,s])=>(c||'–')+'/'+(s||'–'))).join(', ')))
 }).join(''):'')+
 detail('Dizin istatistikleri',small('Arama sonuçları, bağımsız kanıt sayıları değildir.')+p('Rivayet kaydı · '+d.nakil+' / Görüş ayrılığı kaydı · '+d.ihtilaf)+sec(d.say,(k,n)=>small(k+' · '+n+' alıntı izi')))+
 detail('Tefsir dizini · '+d.f.length+' eser',small('Sayılar dizindeki parça sayısıdır. Eserlerin tamamının okunduğu anlamına gelmez.')+d.f.map(([i,n])=>'<p><b>'+esc(V.eser[i].ad)+'</b><br>'+esc(V.eser[i].muellif)+' · '+esc(i)+' · '+n+'</p>').join(''))+
 detail('Vahiy · Otomatik özet', (V.ozet[k]?.maddeler||[]).map(x=>p(x.mesele)+p(x.ozet)).join(''))+
 detail('Vahiy · Görüş ayrılıkları', (V.gorus[k]||[]).map(t=>p(t.ad)+small('Vahiy’deki makine özetleri')+t.eserler.map(x=>small(x.w+' · '+(t.etiketler[x.e]||''))+p(x.ozet)).join('')).join(''));
}
function ayet(k){
 let r=D.ayet[k],ys=byPlace[k]||[],n=keys(D.ayet),j=n.indexOf(k);
 onMap(ys);
 let tb=unique(r.tarama.map(x=>x.olay)).map(fis).join('');
 return title('Ayet · '+k,ref(k))+locations(ys)+(dersAdres(k)?dersLink(dersAdres(k).n,dersAdres(k).s):'')+'<div class="ar" lang="ar">'+esc(r.metin)+'</div>'+
 '<div class="row">'+(j?chip('a/'+n[j-1],'← '+ref(n[j-1])):'')+chip('ayet/'+k.split(':')[0],'Sûre')+(j<n.length-1?chip('a/'+n[j+1],ref(n[j+1])+' →'):'')+'</div>'+
 (r.notlar.length?r.notlar.map(t=>note('<b>'+esc(t.konu)+'</b>'+p(t.inceleme)+(t.tur==='yakın okuma'?'':p(t.sinir))+small(t.dayanak))).join(''):small('Bu ayet için ayrı bir araştırma notu henüz yazılmadı.'))+
 (D.birlikte[k]?'<h3>Birlikte okuyun</h3>'+aylinks(D.birlikte[k]):'')+
 '<p>'+kaynakBag(k)+'</p>'+sozKimin(k)+inisNotu(k)+(ekBag[k]||[]).map(([i,b])=>ekSatir(i)+small(b)).join('')+izler(k)+
 (k==='11:29'||k==='26:114'||k==='6:52'?'<h3>İnananları uzaklaştırma talebi</h3>'+aylinks(['11:29','26:114','6:52','18:28']):'')+
 (r.p.length?'<h2>Kıssa ve siyer</h2>'+r.p.map(k=>codeLink(k,D.ps[k])).join('')+bagYerleri(r.b)+r.b.map(bag).join(''):'')+
 r.t.map(t=>note('<b>'+esc(t.olay_adi)+'</b>'+small('Önerilen olay tarihi · '+date(t))+p(t.ne))).join('')+
 r.ayri.map(x=>detail('Alternatif tarih önerisi',p(x.ne)+p(x.itiraz)+small(x.dayanak))).join('')+
 r.riv.map(x=>small(x.kayit+' · '+x.baslik)).join('')+
 (r.tarama.length?'<h3>Siyer taraması</h3>'+r.tarama.map(t=>detail(t.olay+' · '+t.kapsam+' · '+t.tur,small('Otomatik tarama, iniş sebebini kesinleştirmez.')+D.iz[t.olay][t.kapsam].map(x=>p(D.eser[x.eser].ad+' · '+x.yer+(x.indi?' · iniş kalıbı adayı':''))).join(''))).join('')+tb:'')+
 r.arka.map(x=>{let a=D.arka[x.kimlik];return detail(x.kapsam+' · '+a.konu,p(a.ortak)+p(a.fark)+small('Benzerliğe güven · '+tr(a.guven)+' · Benzerlik aktarım kanıtı değildir.'))}).join('')+vahiy(k);
}
function render(){
 if($('dlg').open)$('dlg').close();
 [page,code]=(location.hash.slice(1)||'ana').split('/');
 selected=[];region='hicaz';route='';let out='';
 try{
 switch(page){
 case 'ders':out=ders(code);break;
 case 'ek':out=ekOlay(code);break;
 case 'inis':case 'ekler':case 'eserler':out=dizinSayfa(page);break;
 case 'ana':selected=['hicr','mekke'];out=home();break;
 case 'kissa':out=title('439 bölüm · 31 başlık','Kıssalar')+dersler()+ln('siyer','Hz. Muhammed · Siyer','56 olay')+detail('Kıssa ve siyer örnekleri',ln('s/017-059-059-salih','Sâlih · Safâ talebi')+ln('s/011-025-049-nuh','Nûh · Dışlama talebi')+ln('s/005-041-043-musa','Mûsâ · Mâide’de iki dava')+ln('s/012-003-111-yusuf','Yûsuf · Kıssa anlatma isteği'),true)+small('Peygamberlerin yanı sıra kimliği veya konumu tartışılan kişiler ve topluluklar da ayrı başlıklarda incelenir.')+keys(byPerson).map(i=>ln('k/'+i,D.ad[i],byPerson[i].length+' bölüm')).join('');break;
 case 'k':out=kisi(code);break;
 case 's':out=donem(code);break;
 case 'p':out=pasaj(code);break;
 case 'siyer':out=title('Hz. Muhammed · 56 olay','Siyer')+'<div class="izlek">'+ln('ekler','Ek olaylar','256 kayıt')+ln('eserler','Kaynaklar','1.896 okuma')+'</div>'+detail('Konumu işaretlenmeyen olaylar · '+keys(D.olay).filter(i=>!byEvent[i]).length,keys(D.olay).filter(i=>!byEvent[i]).map(i=>olayLink(i)+small(D.konum[i])).join(''))+small('Tarih aralıkları olaylara aittir. Her olayın bir ayetle bağlantısı kurulmuş olmayabilir.')+keys(D.olay).sort((a,b)=>D.olay[a].en_erken-D.olay[b].en_erken).map(olayLink).join('')+detail('Siyer taramasındaki 403 dosya',keys(D.siyer).sort().map(i=>ln('f/'+i,i,D.siyer[i][0].ne)).join(''));break;
 case 'f':onMap(keys(Y).filter(i=>Y[i].fis?.includes(code)));out=title('Olay kaynakları',code)+locations(selected)+fis(code)+ekOkuma(code)+aylinks(keys(D.ayet).filter(k=>D.ayet[k].tarama.some(x=>x.olay===code)));break;
 case 'o':out=olay(code);break;
 case 'a':out=ayet(code);break;
 case 'ayet':{
  let s=V.adi[code]?code:'1',n=V.adi[s].ayet;
  out=title('114 sûre · 6.236 ayet','Ayetler')+(D.dersler[s]?dersLink(1,s):'')+ln('inis','İniş rivayetleri','748 ayet · 1.343 not')+'<div class="top"><select id="sure" aria-label="Sûre">'+sec(V.adi,(i,r)=>opt(i,i+' · '+r.tr))+'</select><input id="no" type="number" aria-label="Ayet" min="1" max="'+n+'" placeholder="Ayet"><button id="git">Git</button></div>'+rule+
  Array.from({length:n},(_,j)=>{let k=s+':'+(j+1);return chip('a/'+k,j+1,!!D.ayet[k].notlar.length)}).join('')+small('Koyu düğmelerde araştırma notu var.')+detail('Türkçe not bulunan ayetler · '+notlu.length,notlu.map(k=>ln('a/'+k,ref(k),D.ayet[k].notlar.map(t=>t.konu).join(' · '))).join(''));break}
 case 'kok':{let q=decodeURIComponent(code);out=title('Vahiy · Kelime kökü',q)+small('Aynı kök farklı anlamlar taşıyabilir.')+aylinks(byRoot[q]);break}
 case 'y':out=yer(code);break;
 case 'rota':out=rota(code);break;
 case 'bolge':region=code;out=title('Yer dizini',names[code])+(code!=='hicaz'?chip('y/'+code,'Hicaz haritasına dön'):'')+placeList(code);break;
 case 'bilgi':out=title('3.7 · Araştırma kopyası','Harita nasıl okunur?')+
 p('Bu görünümde kıssanın geçtiği yer, siyer olayının konumu ve ayetin iniş dönemi ayrı değerlendirilir. Kaynak işaretleri tarihî yapıların bugünkü kesin yerini göstermez. Her pasajın bir yeri yoktur.')+
 p('Dolu mavi işaretler ölçülmüş veya kaynakta yer alan konumları, içi boş işaretler yaklaşık veya temsilî konumları gösterir. Karttaki etiket ayrıntıyı verir. Mahalle sınırları yaklaşık, bütün güzergâhlar modeldir.')+
 p('Arapça metinde harekesiz, Türkçe notlarda konu veya ifadeyle arama yapılabilir. Mûsâ ve Yûsuf derslerine Kıssalar sekmesinden ulaşılır.')+
 p('Haritayı sürükleyin, iki parmakla veya + ve − ile yakınlaşın. Yerler düğmesi o ölçekteki bütün kayıtları açar. Arama, kişi ve olay adları ile sûre ve ayet numaralarını kabul eder.')+
 '<h2>Kaynaklar</h2>'+ext('https://github.com/biraristo/peygamber-atlasi','Peygamber Atlası')+p('Mûsâ ve Yûsuf derslerindeki sahneler ve sorular bu çalışma için hazırlandı. Gökyüzü çizimi temsilîdir. Ayet bağlantıları metin içi karşılaştırma önerisidir.')+
 ext('https://islamansiklopedisi.org.tr/etiyopya','TDV · Etiyopya')+p('Habeşistan hicreti ve Şuayba limanı.')+
 p('Ana veri, kıssa, güven notları, olaylar ve siyer fişleri. Arapça metin, projenin simple.json kaydından.')+
 ext('https://github.com/biraristo/Mekke/tree/0ed489d8f600e87cc8503f75f8fdb071d0215243','Mekke 600+')+
 p('Arazi, yer tarifleri, kabile bölgeleri ve yollar. EZ · Ezrakî, Ahbâru Mekke. ID · İbnü’d-Diyâ, Târîh Mekke. TDV · İslâm Ansiklopedisi. Yer kayıtlarında özgün kaynak kısaltmaları korundu.')+
 small('Contains modified Copernicus DEM data. © DLR e.V. (2010–2014) and © Airbus Defence and Space GmbH (2014–2018) provided under COPERNICUS by the European Union and ESA. All rights reserved.')+
 ext('https://github.com/biraristo/Vahiy-/tree/05831121b3997d372c69f799fca2d85fa1f4761f','Vahiy++')+
 p('Sûre ve ayet konumları, kelime kökleri, Quranpedia konu ve tefsir dizinleri, HadeethEnc hadis atıfları, Corpus Coranicum karşılaştırmaları (CC BY 4.0), Crossref yayın adayları. Dizin taraması tek başına yorum veya nüzûl hükmü vermez.')+
 ext('https://corpuscoranicum.de','Corpus Coranicum')+' · '+ext('https://creativecommons.org/licenses/by/4.0/','CC BY 4.0')+p('Proje içi kullanım kopyası. Kaynak dosyalardaki hak ve lisans notlarını koruyun.');break;
 default:throw Error('Kayıt yok')
 }
 }catch(e){console.error(e);out=title('Atlas','Kayıt açılamadı')+chip('ana','Haritaya dön');region='hicaz';selected=[]}
 const reading=page==='ders'&&!!dersAdres(code);
 if(!reading)$('sahne').replaceChildren();
 $('sahne').hidden=!reading;$('map').hidden=reading;
 document.body.classList.toggle('ders',reading);
 article.innerHTML=out+'<div class="end">'+chip('bilgi','Yöntem ve kaynaklar')+chip('ana','Başlangıç')+'</div>';
 article.scrollTop=0;window.scrollTo(0,0);
 if($('secDers')){
  const {s,n,rows}=dersAdres(code);
  $('secDers').value=rows.find(x=>n>=+x.bas&&n<=+x.son).bas;
  $('secDers').onchange=e=>go(dersYol(s,e.target.value));
  $('yazdir').onclick=()=>window.print();
 }
 if($('sirala'))$('sirala').onchange=e=>$('pasajlar').innerHTML=pasajlar(code,e.target.value);
 if($('sure')){
  $('sure').value=code||1;$('sure').onchange=e=>go('ayet/'+e.target.value);
  const git=()=>{let k=$('sure').value+':'+Number($('no').value);if(D.ayet[k])go('a/'+k);else{$('no').required=true;$('no').reportValidity()}};
  $('git').onclick=git;$('no').onkeydown=e=>{if(e.key==='Enter')git()};
 }
 document.querySelectorAll('nav a').forEach(a=>a.classList.toggle('on',a.hash==='#'+(['k','p','s','kissa','ders'].includes(page)?'kissa':['f','o','siyer','ekler','ek','eserler'].includes(page)?'siyer':['a','ayet','kok','inis'].includes(page)?'ayet':'ana')));
 $('durum').textContent=page==='s'?'Siyer olaylarının yerleri':page==='ana'?'Kıssa ve siyer':route?'Model güzergâh':!selected.length?'Genel görünüm':selected.length+' yer seçili';
 document.title=article.querySelector('h1').textContent+' · Peygamber Atlası';
 if(!reading)resize();
 if($('dAra'))dizinBaslat(page);
}
function openSearch(m='all'){
 mode=m;$('dt').textContent=m==='all'?'Atlas içinde ara':m==='kabile'?'Temsilî mahalleler':names[region]+' · Yerler';
 $('q').value='';list();$('dlg').showModal();$('q').focus();
}
function list(){
 let q=fold($('q').value.trim());
 if(mode==='kabile'){$('sonuc').innerHTML=M.kabile.filter(x=>fold(x.ad).includes(q)).map(x=>detail(x.ad,p(x.bilgi)+small(x.kaynak))).join('');return}
 let result=search.filter(r=>(mode!=='yer'||Y[r[0].slice(2)]?.grup===region&&r[0].startsWith('y/'))&&r[3].includes(q));
 let ay=q.match(/^(\d+)[: /](\d+)$/);
 if(ay&&mode==='all'){let k=ay[1]+':'+ay[2];if(D.ayet[k])result=[['a/'+k,ref(k),'Ayete git'],...result.filter(r=>r[0]!=='a/'+k)]}
 $('sonuc').innerHTML=small(result.length+' sonuç'+(result.length>250?' · İlk 250 gösteriliyor. Aramayı daraltın.':''))+result.slice(0,250).map(r=>ln(...r)).join('');
}
$('dlg').onclick=e=>{if(e.target.closest('a'))$('dlg').close()};
$('q').oninput=list;$('q').onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();e.stopPropagation();$('sonuc').querySelector('a')?.click()}};
$('ara').onclick=()=>openSearch();$('yerler').onclick=()=>openSearch('yer');
$('geri').onclick=()=>history.state?.atlas?history.back():go('ana');
let notlu=[];
async function boot(){
 let bytes=Uint8Array.from(atob($('data').textContent),c=>c.charCodeAt(0));
 D=await new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).json();
 M=D.m;Y=M.yer;V=D.v;
 notlu=keys(D.ayet).filter(k=>D.ayet[k].notlar.length);
 const push=(i,t,s)=>search.push([i,t,s,fold(t+' '+s)]);
 for(let [i,r] of pairs(Y)){
  for(let k of r.ay||[])(byPlace[k]??=[]).push(i);
  for(let k of r.olay||[])(byEvent[k]??=[]).push(i);
  push('y/'+i,r.ad,names[r.grup]+' · Yer');
 }
 for(let [i,p] of pairs(D.ps))(byPerson[p.peygamber]??=[]).push(i);
 push('ders/28:23','Mûsâ · Medyen’den Kārûn’a','Kasas 1–88 · Ders görünümü');
 push('inis','İniş rivayetleri','748 ayet');
 push('ekler','Ek siyer olayları','256 olay');
 push('eserler','Olay kaynakları','Hadis, tefsir ve araştırma');
 for(const [i,x] of pairs(D.ekOlay)){
  push('ek/'+i,x.ad,[x.yil,x.yer].join(' · '));
  for(const b of x.ayet_baglari||[])for(const k of b.adres)(ekBag[k]??=[]).push([i,b.aciklama]);
 }
 push('ders/4','Yûsuf · Rüyadan kavuşmaya','Ders görünümü · 111 ayet');
 push('siyer','Hz. Muhammed','Siyer · 56 olay');
 for(let i in byPerson)push('k/'+i,D.ad[i],'Kıssa dizini');
 for(let [i,r] of pairs(D.olay))push('o/'+i,r.ad,'Siyer · '+date(r));
 for(let [i,r] of pairs(D.ps))push('p/'+i,D.ad[r.peygamber]+' · '+span(r),r.sahne);
 for(let [i,r] of pairs(D.siyer))push('f/'+i,i,r[0].ne);
 for(let [k,r] of pairs(V.ayet)){
  for(let x of r.r)(byRoot[x]??=[]).push(k);
  let card=D.ayet[k];
  push('a/'+k,ref(k),'Ayet · '+k+' '+card.notlar.map(x=>x.konu).join(' '));
  search.at(-1)[3]+=' '+fold(card.metin+' '+card.notlar.map(t=>t.inceleme).join(' '));
 }
 $('bolge').innerHTML=sec(names,(k,t)=>opt(k,k==='hicaz'?'Hicaz':t));$('yol').innerHTML=opt('','Güzergâhlar')+sec(M.yol,(i,r)=>opt(i,r.ad));
 window.onhashchange=()=>{history.replaceState({atlas:true},'');render()};window.onresize=resize;
 resize();render();
}
boot().catch(e=>{console.error(e);article.textContent='Atlas yüklenemedi. Dosyayı güncel Chrome, Firefox veya Safari’de açın.'});
