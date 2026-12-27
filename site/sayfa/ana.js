
const E=[
 ["once","Peygamberlikten önce","569-610","#171b38","Vahiy henüz başlamamıştı. Bu yıllara değinen ayetler sonradan indi."],
 ["baslangic","Vahyin başlaması","610-613","#4a3f75","Çevresi küçüktü, çağrı üç yıl gizli sürdü."],
 ["baski","Açık davet ve baskı","613-622","#8a3b3a","Çoğunun yılı kesin bilinmiyor."],
 ["kayip","Göç, boykot ve kayıplar","615-622","#9c4f24","Mekke'nin son yılları. Koruyucularını kaybetti, yeni bir yurt aradı."],
 ["medine1","Medine'de kuruluş ve savaş","622-627","#2c6446","Artık karşısında Tevrat'ı bilen komşular ve savaşan bir Kureyş vardır."],
 ["medine2","Barış ve son yıllar","627-632","#1c5560","Hudeybiye'den vefatına kadar."],
 ["belirsiz","Yılı bilinmeyen olaylar","","#4b4a55","Rivayetler bu olaylar için yıl vermiyor. Yerlerini uydurmamak için ayrı tuttuk."]];
const SINIF={D:"Doğrudan ilgili",V:"Rivayetler ayrılıyor",Y:"Konusu yakın",K:"Kıssa örneği"};
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"})[c]);
const getir=u=>fetch(u).then(r=>{if(!r.ok)throw Error(u);return r.json()});
const V=await getir("veri.json").catch(()=>{$("ana").innerHTML='<p style="color:#fff;padding:60px 20px;text-align:center">Olaylar yüklenemedi. Sayfayı yenileyin.</p>'});
if(V){
const O=new Map(V.olay.map(o=>[o.id,o])),A={},PARCA=[2,3,4,5,6,7,9,11,14,16,18,20,22,25,28,33,38,43,57,114],sure=async n=>{const i=PARCA.findIndex(x=>n<=x)+1;try{return(await(A[i]??=getir(`ayet/${i}.json`)))[n]}catch(e){delete A[i];throw e}};
const ref=(n,b,e)=>V.sure[n]+" "+n+":"+b+(e>b?"-"+e:""), ad=p=>V.ad[p], n5=n=>n+"'"+["","i","si","ü","ü","i"][n];
const TUR={olay:"Ayet bu olaya bağlanıyor.",donem:"Ayet bu döneme bağlanıyor, belli bir güne değil.",muhatap:"Ayet bu olayın içindeki kişilere sesleniyor. İndiği yıl bilinmiyor."};
const DAY={"ayette-acik":"Ayetin kendi sözü",rivayet:"Rivayet",mufessir:"Tefsir yorumu",yorum:"Yorum"};
const GUV={yuksek:[3,"Güçlü"],orta:[2,"Orta"],dusuk:[1,"Zayıf"]};
const HIT={peygamber:"Peygamber'e","karsi-cikanlar":"Karşı çıkanlara",muminler:"Müminlere","ehl-i-kitap":"Kitap ehline",munafiklar:"İkiyüzlülere","birden-cok":"Birden çok kesime",belirsiz:"Kime söylendiği belirsiz"};
const BAG=(k,n)=>k=="A"?"Ayet olayı kendisi anlatıyor":k=="R"?`İniş rivayeti var, beş tefsirden ${n5(n)} aktarıyor`:k=="T"?"Konuyla ilgili, iniş rivayeti bulunmadı":"Kıssanın geçtiği yer";
const kaynak=o=>o.kay?.length?"Kaynak: "+esc(o.kay.join("; ")):o.h?"Kaynak: aşağıdaki hadis":o.ay.some(a=>(a[3]=="A"||a[3]=="R")&&a[4])?"Kaynak: aşağıdaki ayetlerin tefsirlerindeki rivayetler":o.dn?"Kaynak: "+esc(o.dn):"Bu anlatının kaynaktaki yeri henüz gösterilmedi";
const SV={a:["Ayette açık",1],g:["Güçlü",.75],o:["Orta",.5],z:["Zayıf",.25],t:["Tartışmalı",-1],y:["Konusu yakın",0]},GS={yuksek:"g",orta:"o",dusuk:"z"};
const sv=(k,ek="")=>`<span class="sv"><svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="7" fill="none" stroke="currentColor" stroke-width="1.600"${k=="y"?' stroke-dasharray="2.200 2.200"':""}/>${SV[k][1]>0?`<circle cx="8" cy="8" r="2.500" fill="none" stroke="currentColor" stroke-width="5" stroke-dasharray="${SV[k][1]*15.708} 15.708" transform="rotate(-90 8 8)"/>`:SV[k][1]<0?'<path d="M8 1v14" stroke="currentColor" stroke-width="1.600"/><path d="M8 1a7 7 0 0 1 0 14" fill="currentColor" opacity=".35"/>':""}</svg>${ek}${SV[k][0]}</span>`;
const ks=(u,d)=>u=="yuksek"&&d=="ayette-acik"?"a":GS[u]||"z";
const as=(a,o)=>a[5]=="V"?"t":a[5]=="Y"?"y":a[5]=="K"?(x=>x?ks(x.u,x.d):null)(o.var.flatMap(v=>v[1]).find(x=>x.n==a[0]&&x.b==a[1]&&x.e==a[2]&&GUV[x.u])):a[3]=="A"?"a":a[3]=="R"&&a[4]>1?"g":"o";
const eniyi=o=>{if(o.tur=="K")return o.gu?ks(...o.gu):null;const l=o.ay.map(a=>as(a,o)).filter(Boolean);return[..."agozty"].find(k=>l.includes(k))};
let acik=null;
const ANLAT=ev=>{const m={};V.olay.forEach(o=>{if(o.evre==ev&&o.tur=="K")o.var.forEach(x=>m[x[0]]=(m[x[0]]||0)+1)});const l=Object.keys(m).sort((a,b)=>m[b]-m[a]).slice(0,9);return l.length>2?`<div class="anlat"><h3>Bu yıllarda ona anlatılanlar</h3><p>Bir ada dokunun, kıssası iniş sırasıyla açılsın.</p><div>${l.map(p=>`<button data-yol="${p}">${esc(ad(p))}</button>`).join("")}</div></div>`:""};
// kronoloji: önce tarih, sonra o tarihin olayları
const DN=E.filter(e=>e[0]!="belirsiz"),GRP=Object.fromEntries(DN.map(e=>[e[0],V.grup.filter(g=>g[1]==e[0])]));
const kart=(o,j)=>`<li class="o${o.one?"":" ufak"}${j%2?" sag":""}" id="o-${o.id}"><button class="k" aria-expanded="false" data-o="${o.id}">${o.one?`<small>${esc(o.ad)}</small><strong>${esc(o.cm)}</strong>`:`<strong>${esc(o.cm||o.ad)}</strong>`}<span>${esc(o.tur=="K"?o.yer:[o.yil||"Yılı bilinmiyor",o.yer].filter(Boolean).join(", "))}</span></button></li>`;
const kapali=(g,l,ac,kap)=>l.length?`<div class="dgl"><button class="dgb" data-ar="${g}" aria-expanded="false" data-ac="${ac}">${ac}</button><ol class="ol2" id="dl-${g}" hidden>${l.map(kart).join("")}</ol></div>`:"";
const sahne=e=>["dik","yatay"].map(b=>{const[h,d]=V.isik[e[0]][b];return`<div class="shb ${b}" style="--h:${h}"><img src="sahne/${e[0]}-${b}.webp" alt="" ${e[0]=="once"?"":'loading="lazy"'} decoding="async"><svg viewBox="0 0 1000 1000" preserveAspectRatio="none" aria-hidden="true"><path class="hl" d="${d}"/><path d="${d}"/></svg></div>`}).join("");
$("ana").innerHTML=DN.map((e,i)=>{const ks=V.olay.filter(o=>o.evre==e[0]&&o.tur=="K"),kiss=ANLAT(e[0])+kapali("k-"+e[0],ks,`Bu yıllarda inen ${ks.length} kıssa anlatımı`);return`<section id="${e[0]}" class="d-${e[0]}" style="--hd:${V.isik[e[0]].dik[0]};--hy:${V.isik[e[0]].yatay[0]};--c:${V.isik[e[0]].renk};--o:${i?V.isik[DN[i-1][0]].renk:"#171b38"}">
<div class="sah">${sahne(e)}<div class="bas"><i></i><b>${e[2].replace("-","–")}</b><h2>${e[1]}</h2><p>${e[4]}</p><i></i></div></div>
<div class="gvd"><div class="dok" aria-hidden="true"></div>${GRP[e[0]].map(g=>{const son=g[0]=="y632"?kiss:"";const l=V.olay.filter(o=>o.g==g[0]),a=l.filter(o=>o.one),b=l.filter(o=>!o.one);
return son+`<div class="gr" id="g-${g[0]}"><div class="trh"><h3>${esc(g[2])}</h3><p>${esc(g[3])}</p></div>${a.length?`<ol class="ol1">${a.map(kart).join("")}</ol>`:""}${kapali(g[0],b,a.length?`Bu tarihten ${b.length} olay daha`:`${b.length} olayı göster`)}</div>`}).join("")}
${e[0]=="medine2"?"":kiss}</div></section>`}).join("")+'<div class="bitis" aria-hidden="true"></div>';
$("donem").innerHTML=DN.map(e=>`<li><button data-ev="${e[0]}">${e[2].split("-")[0]+" "+({once:"Öncesi",baslangic:"Vahiy",baski:"Baskı",kayip:"Göç",medine1:"Medine",medine2:"Barış"})[e[0]]}</button></li>`).join("");
const guc=(u,d)=>`<span class="guven">${sv(ks(u,d))}<span>${ks(u,d)=="a"?"":DAY[d]||""}</span></span>`;
const ayet=(n,b,e,k,c,s,t,g,tf)=>`<figure class="ayet" data-s="${n}" data-b="${b}" data-e="${e}"><figcaption><button class="ayb" data-ayb="${n}:${b}">${esc(ref(n,b,e))}</button>${g?sv(g):""}</figcaption>${t?`<p class="ilgi"><b>Olayla ilgisi:</b> ${esc(t)}</p>`:""}<div class="vs"></div>${k&&s&&s!="K"?`<p class="dyn">${BAG(k,c)}${tf?.length?": "+tf.map(esc).join(", "):""}</p>`:""}</figure>`;
const vs=(a,b,e)=>{let r="";for(let i=b;i<=e;i++)r+=`<div class="v"><p lang="ar">${a[i][0]}</p><p class="tr">${i}. ${esc(a[i][1])}</p></div>`;return r};
const doldur=k=>k.querySelectorAll("figure[data-s]").forEach(async f=>{const {s,b,e}=f.dataset,t=f.querySelector(".vs");
 try{const a=await sure(s),kes=e-b>4?+b+1:+e;t.innerHTML=vs(a,+b,kes)+(kes<e?`<button class="sonra" data-son="${kes+1}">Kalan ${e-kes} ayeti göster</button>`:"")}catch{t.innerHTML=`<p class="v">Ayet metni yüklenemedi. Olayı kapatıp yeniden açın.</p>`}});
const kad=k=>V.kisi[k]?.[0]||k,noktalar=o=>o.yn||[];
const grup=(o,t)=>o[t].length?`<h4>${t=="yok"?"Önerilmiş, kanıtı yetmeyenler":o.tur=="K"?"Bu surede anılanlar":"Örnek verilen peygamberler"}</h4>${t=="yok"?"<small>Kitaplarda bu olaya bağlanmış, ama dayanağı yeterli bulunmamış kıssalar.</small>":""}<div class="kisi ${t}">${o[t].map(([p])=>`<button data-t="${t}" data-p="${p}" aria-expanded="false">${esc(ad(p))}</button>`).join("")}</div><div class="d" data-d="${t}" hidden></div>`:"";
const hadis=o=>o.h?`<h4>Hadisler</h4><div class="liste">${o.h.map(x=>`<blockquote class="had"><p>${esc(x[2])}</p><cite><a href="https://sunnah.com/${x[1]}" target="_blank" rel="noopener">${x[0]}</a></cite></blockquote>`).join("")}</div>`:"";
const zinc=o=>{if(!o.zi)return"";const[a,b,t]=o.zi,d=(i,s)=>i?`<button data-git="${i}"><small>${s}</small>${esc(O.get(i).ad)}</button>`:"";return`<h4>Öncesi ve sonrası</h4>${t?`<p>${esc(t)}</p>`:""}<div class="git">${d(a,"Önceki")}${d(b,"Sonraki")}</div>`};
const bas=o=>o.bs?`<h4>Başka olaya ait ayetler</h4><small>Kimi listede bu olayın yanında geçer. Denetleyince buradan ayırdık.</small>${o.bs.map(x=>`<p><b>${esc(ref(x[0],x[1],x[2]))}.</b> ${esc(x[3])}</p>`).join("")}`:"";
// ne oldu: denetlenmiş uzun metin varsa o, yoksa kısa anlatım ve ayrıntısı
const anlatim=o=>{if(o.uz?.[0])return`<h4>Ne oldu</h4>${o.uz[0].split(/\n+/).map(x=>`<p>${esc(x)}</p>`).join("")}${o.uz[2]?`<h4>Kesin olmayan yerler</h4><p>${esc(o.uz[2])}</p>`:""}${o.uz[1]?`<p class="kay">Kaynak: ${esc(o.uz[1])}</p>`:""}`+onem(o);
 const t=[o.anl==o.cm&&o.dt?"":o.anl,o.dt].filter(Boolean);return`<h4>${o.tur=="K"?"O sırada ne oluyordu":"Ne oldu"}</h4>${t.map(x=>`<p>${esc(x)}</p>`).join("")}`+onem(o)};
const onem=o=>o.an?`<h4>Neden önemli</h4><p>${esc(o.an)}</p>`:"";
// aynı dönemde inen surelerde anlatılan peygamberler, iniş sırasıyla
const DORN={};const ornek=o=>{if(o.tur=="K")return"";const ev=V.grup.find(g=>g[0]==o.g)?.[1],l=DORN[ev]??=V.olay.filter(x=>x.tur=="K"&&x.evre==ev);if(!l.length)return"";
 const sat=x=>`<li><button data-git="${x.id}"><b>${esc(x.yer)}</b><span>${esc([...new Set(x.var.map(v=>ad(v[0])))].join(", "))}</span>${x.mes?`<em>${esc(x.mes)}</em>`:""}</button></li>`;
 return`<h4>${E.find(e=>e[0]==ev)[2].replace("-","–")} arasında ona anlatılan peygamberler</h4><small>İniş sırasıyla dizildi. Bu surelerin yılı kesin bilinmiyor, bu yüzden olaya değil aynı döneme bağlandı.</small><ol class="orn">${l.slice(0,4).map(sat).join("")}</ol>${l.length>4?`<details><summary>Sonraki ${l.length-4} sure</summary><ol class="orn" start="5">${l.slice(4).map(sat).join("")}</ol></details>`:""}`};
const panel=o=>`<div class="p">${o.bz=="tek"?`<p class="not">Bu olay tek bir habere dayanıyor${o.bk?": "+esc(o.bk):""}.</p>`:o.bz?`<p class="fark">${o.bz=="zayif"?"Bu anlatımın dayanağı zayıf. Kesin bilgi diye okunmamalı.":"Bu anlatım tartışmalı. Kaynakların ayrıldığı yerler aşağıda."}</p>`:""}${anlatim(o)}${o.tur!="K"?`${o.ki?.length?`<h4>Kimler geçiyor</h4><div class="adam">${o.ki.map(k=>`<button data-k="${esc(k)}">${esc(kad(k))}</button>`).join("")}</div>`:""}${noktalar(o).length?`<button class="haritada" data-h="${o.id}">Haritada gör: ${esc(o.yer)}</button>`:""}${o.yf?`<p class="kay">Olayla ilgili öteki yerler: ${o.yf.map(esc).join(", ")}.</p>`:""}`:""}${o.tur=="K"?(o.mes?`<div class="mesaj"><h4>Peygamber'e mesajı</h4><p>${esc(o.mes)}</p><small>${guc(...o.gu)}</small></div>`:`<h4>Peygamber'e mesajı</h4><p>Bu suredeki kıssa için Peygamber'e yönelik bir mesaj kaydımız yok. Sözün kime söylendiği aşağıda, adlara dokununca açılır.</p>`)+
 (o.nt?`<h4>Dikkat</h4><p>${esc(o.nt)}</p>`:"")+(o.tart?`<h4>Yeri tartışmalı</h4><p>İniş sıralamaları bu surenin yeri konusunda birbirinden çok ayrılıyor.</p>`:"")+(o.bl?.length?`<details><summary>Bu ayetler ayrı mı indi?</summary>${o.bl.map(x=>`<p>${esc(x)}</p>`).join("")}</details>`:"")+`<button class="oku" data-sure="${o.id.slice(1)}">Surenin yerini gör</button>`:""}
${o.ay.length?`<h4>İlgili ayetler</h4><div class="liste">${o.ay.map(a=>ayet(a[0],a[1],a[2],a[3],a[4],a[5],a[6],a[5]?as(a,o):null,a[7])).join("")}</div>`:""}${hadis(o)}${grup(o,"var")}${ornek(o)}${eserler(o)}${o.hy?`<p class="dgr">${o.hy==1?"Bu olay hadis ve tefsir kitaplarında henüz ayrıca aranmadı. Yukarıda görünmeyen kitaplar onu anlatmıyor demek değildir.":"Hadis ve tefsir kitaplarında arandı, okunan metinlerde karşılığı görülmedi. Bu, hiç geçmiyor demek değildir."}</p>`:""}${bagYaz(o)}${o.kt?`<div data-kt="${o.id}"></div>`:""}${o.tur=="K"&&o.pp?.length?tanikDugme(o.pp,o.id.slice(1),o.es>1?o.es+" eser ne diyor":"Kaynağı ne diyor"):""}
<details><summary>Tarih, sıra ve kaynak</summary><p class="neden"><b>Neden burada?</b> ${esc(o.nb)}</p>${o.tn?`<h4>Tarihi tartışmalı</h4><p>${esc(o.tn)}</p>`:""}${o.tur!="K"?`<p>${o.en?"Kaynaklar yukarıda, eserler bölümünde":kaynak(o)}.${o.dt?` ${o.dn?`Uzun anlatımı ${esc(o.dn)} metniyle karşılaştırdık.`:"Uzun anlatımı henüz bir kaynak metniyle karşılaştıramadık."}`:""}</p>`:""}${bas(o)}</details>
${o.yok.length?`<details><summary>Kanıtı yetmeyen öneriler</summary>${grup(o,"yok")}</details>`:""}${zinc(o)}</div>`;
const detay=(l,o)=>l.map(x=>{const ay=x.c=="ayakta",r=esc(ref(x.n,x.b,x.e));
 if(o.tur=="K")return`<dl><div><dt>${HIT[x.h]} (${r})</dt><dd>${esc(x.i)}</dd><dd>${guc(x.u,x.d)}</dd></div></dl>`;
 return`<dl><div><dt>${ay?"Olay ile ayetin ilişkisi":"Önerilen ilişki"} (${r})</dt><dd>${esc(x.i)} ${ay?TUR[x.t]:""}</dd></div>`+
 `<div><dt>${ay?"Neye dayanıyor":x.c=="curudu"?"Neden tutmadı":"Neden yetmedi"}</dt><dd>${esc(x.g)}</dd></div>`+
 (ay&&GUV[x.u]?`<div><dt>Bağın gücü</dt><dd>${guc(x.u,x.d)}</dd></div>`:"")+`</dl>`+(ay?"":ayet(x.n,x.b,x.e))}).join("");

const sabit=(el,f)=>{const a=el.getBoundingClientRect().top;f();scrollBy({top:el.getBoundingClientRect().top-a,behavior:"instant"})};
const kapat=()=>{if(!acik)return;const li=$("o-"+acik);li.classList.remove("acik");li.querySelector(".p").remove();li.querySelector(".k").setAttribute("aria-expanded","false");acik=null};
const ac=id=>{const li=$("o-"+id);li.classList.add("acik");li.insertAdjacentHTML("beforeend",panel(O.get(id)));li.querySelector(".k").setAttribute("aria-expanded","true");acik=id;doldur(li);eserDoldur(li)};
const kisi=b=>{const p=b.closest(".p"),eski=b.getAttribute("aria-expanded")=="true",o=O.get(acik);
 p.querySelectorAll("[data-p]").forEach(x=>x.setAttribute("aria-expanded","false"));p.querySelectorAll(".d").forEach(d=>{d.hidden=true;d.innerHTML=""});
 if(eski)return;b.setAttribute("aria-expanded","true");
 const d=p.querySelector(`[data-d=${b.dataset.t}]`);d.hidden=false;d.innerHTML=detay(o[b.dataset.t].find(x=>x[0]==b.dataset.p)[1],o)+`<button class="oku" data-yol="${b.dataset.p}">${esc(ad(b.dataset.p))} kıssasını baştan izle</button>`;doldur(d)};
const ust=()=>innerWidth>820?132:66;
const liste=(g,ac)=>{const l=$("dl-"+g),b=document.querySelector(`[data-ar="${g}"]`);l.hidden=ac?false:!l.hidden;if(l.hidden&&acik&&l.contains($("o-"+acik)))kapat();b.setAttribute("aria-expanded",!l.hidden);b.textContent=l.hidden?b.dataset.ac:"Listeyi kapat"};
const git=id=>{goster("hayat");const li=$("o-"+id);const l=li.closest(".ol2[hidden]");if(l)liste(l.id.slice(3),1);kapat();ac(id);scrollTo({top:li.getBoundingClientRect().top+scrollY-ust(),behavior:"instant"});li.querySelector(".k").focus({preventScroll:true})};
$("ana").addEventListener("click",async e=>{const b=e.target.closest("button");if(!b)return;
 if(b.dataset.o)sabit(b,()=>{const ayni=acik==b.dataset.o;kapat();if(!ayni)ac(b.dataset.o)});
 else if(b.dataset.git)git(b.dataset.git);
 else if(b.dataset.k)atlas("kisi",b.dataset.k);
 else if(b.dataset.yol)goster("yol",b.dataset.yol);
 else if(b.dataset.ar)sabit(b,()=>liste(b.dataset.ar));
 else if(b.dataset.h)atlas("harita",b.dataset.h);
 else if(b.dataset.sure)goster("sure",b.dataset.sure);
 else if(b.dataset.p)sabit(b,()=>kisi(b));
 else if(b.dataset.son){const f=b.closest("figure"),a=await sure(f.dataset.s);b.outerHTML=vs(a,+b.dataset.son,+f.dataset.e)}});
$("donem").addEventListener("click",e=>{const b=e.target.closest("button");if(b)scrollTo({top:$(b.dataset.ev).getBoundingClientRect().top+scrollY-ust()+4})});
// atlas: arama, harita, kişiler
const ic=$("ic"),OL=V.olay.filter(o=>o.tur!="K"),RENK=Object.fromEntries(E.map(e=>[e[0],e[3]])),EAD=Object.fromEntries(E.map(e=>[e[0],e[1]]));
const sade=s=>s.toLocaleLowerCase("tr").normalize("NFD").replace(/[\u0300-\u036f'’‘“”]/g,"").replace(/ı/g,"i");
const KI={};OL.forEach(o=>o.ki.forEach(k=>(KI[k]??=[]).push(o)));
const KL=Object.keys(KI).sort((a,b)=>kad(a).localeCompare(kad(b),"tr"));
const satir=o=>`<button class="sat" data-git="${o.id}" style="--n:${RENK[o.evre]}"><b><i></i>${esc(o.ad)}</b><span>${esc(o.yil||"Yılı bilinmiyor")}, ${esc(o.yer)}</span></button>`;
const ksat=k=>`<button class="sat" data-k="${esc(k)}"><b>${esc(kad(k))}</b><span>${V.kisi[k]?.[1]?esc(V.kisi[k][1])+" ":""}${KI[k].length} olay</span></button>`;
let DZ,sorgu="",hs={g:"hepsi",d:"",s:"",k:"o",p:""};
const dizin=()=>V.olay.map(o=>[o,sade(o.ad),sade([o.yer,/\d/.test(sorgu)?o.yil:"",o.anl,o.dt,o.mes,(o.ki||[]).map(kad).join(" "),o.var.map(x=>ad(x[0])).join(" "),(o.h||[]).map(x=>x[2]+" "+x[0]).join(" "),o.ay.map(a=>V.sure[a[0]]+" suresi "+(a[6]||"")).join(" ")].join(" "))]);
const ayk=q=>q.trim().replace(/\s+(suresi|sûresi|sure)(?=[\s:.])/i,"").replace(/[.]?\s*ayet[ia]?$/i,"").match(/^(.+?)[\s:.]+(\d+)$/);
const bul=q=>{const m=ayk(q);if(m){const n=+m[1]||+Object.keys(V.sure).find(s=>sade(V.sure[s]).replace(/[^a-z]/g,"")==sade(m[1]).replace(/[^a-z]/g,"")),v=+m[2];if(n)return V.olay.filter(o=>o.ay.some(a=>a[0]==n&&a[1]<=v&&a[2]>=v)).map(o=>[0,o])}
 const t=sade(q).split(/\s+/).filter(Boolean);return dizin().map(([o,a,b])=>t.every(x=>a.includes(x)||b.includes(x))?[t.every(x=>a.includes(x))?0:(o.ki||[]).some(k=>{const s=sade(kad(k)+" "+k);return t.every(x=>s.includes(x))})?1:2,o]:0).filter(Boolean).sort((a,b)=>a[0]-b[0])};
let gos=40;
const araCiz=()=>{const s=$("sonuc"),q=sorgu.trim();if(sade(q).length<2){s.innerHTML=`<p class="not">Olay, kişi, yer, konu ya da ayet yazın. Örnek: Bilâl, Uhud, miras, Bakara 142.</p>`;return}
 const am=ayk(q),an=am&&(+am[1]||+Object.keys(V.sure).find(s=>sade(V.sure[s]).replace(/[^a-z]/g,"")==sade(am[1]).replace(/ suresi/,"").replace(/[^a-z]/g,""))),r=bul(q),t=sade(q).split(/\s+/),k=KL.filter(x=>t.every(y=>sade(kad(x)).includes(y)||sade(x).includes(y))).slice(0,6);
 const pp=t.length?Object.keys(V.ad).filter(p=>t.every(y=>sade(ad(p)).includes(y))).slice(0,6):[],sr=Object.keys(V.sure).filter(n=>t.every(y=>sade(V.sure[n]).includes(y))).slice(0,6);
 s.innerHTML=(an&&V.sure[an]?`<h4>Ayet</h4><button class="sat" data-ayt="${an}:${+am[2]}"><b>${esc(V.sure[an])} ${+am[2]}</b><span>Metni, sırası, olayları, kıssası ve kaynakları</span></button>`:"")+(pp.length?`<h4>Peygamberler ve kıssalar</h4>${pp.map(p=>`<button class="sat" data-yol="${p}"><b>${esc(ad(p))}</b><span>Kıssası iniş sırasıyla</span></button>`).join("")}`:"")+(sr.length?`<h4>Sureler</h4>${sr.map(n=>`<button class="sat" data-su="${n}"><b>${esc(V.sure[n])}</b><span>${n}. sure</span></button>`).join("")}`:"")+(k.length?`<h4>Kişiler</h4>${k.map(ksat).join("")}`:"")+(r.length?`<h4>${r.length} olay</h4>${r.slice(0,gos).map(x=>satir(x[1])).join("")}${r.length>gos?`<button class="dugme" data-daha>${r.length-gos} olay daha göster</button>`:""}`:k.length||pp.length||sr.length?"":`<p class="not">Sonuç yok. Daha kısa bir sözcük deneyin.</p>`)};
const kisiCiz=k=>{if(k){const l=KI[k];ic.innerHTML=`<div class="pad"><button class="dugme" data-a="kisi" style="margin:0 0 18px">Tüm kişiler</button><h3>${esc(kad(k))}</h3>${V.kisi[k]?.[1]?`<p style="margin-top:6px">${esc(V.kisi[k][1])}</p>`:""}<h4>Geçtiği ${l.length} olay</h4>${E.map(e=>{const x=l.filter(o=>o.evre==e[0]);return x.length?`<p class="not" style="margin-top:14px">${e[1]}</p>${x.map(satir).join("")}`:""}).join("")}</div>`;return}
 const cok=[...KL].sort((a,b)=>KI[b].length-KI[a].length).slice(0,12);let h="";
 ic.innerHTML=`<div class="pad"><h3>${KL.length} kişi</h3><p class="not">Bir ada dokunun, geçtiği bütün olaylar sırayla açılsın.</p><h4>En çok geçenler</h4><div class="adam">${cok.map(k=>`<button data-k="${esc(k)}">${esc(kad(k))} (${KI[k].length})</button>`).join("")}</div>${KL.map(k=>{const c=kad(k)[0].normalize("NFD")[0],b=c!=h?`<h4>${h=c}</h4>`:"";return b+ksat(k)}).join("")}</div>`};
// harita: gerçek arazi haritası (mekke-harita/modul)
const HM=(()=>{//@@HARITA@@
return{haritaKur,olaylariHazirla}})();
let HR,HH=null,OYR,PYJ;const hkapat=()=>{HH?.kapat();HH=null};
const harita=async id=>{const p=id?.startsWith("p:")?id.slice(2):"",sec=p&&V.ad[p]?{peygamber:p}:id&&O.has(id)?{olay:id}:null;
 ic.innerHTML=`<div class="ha0"><h2>Harita</h2><select id="hd" aria-label="Haritada dönem seç"><option value="">Tüm dönemler</option>${E.map(e=>`<option value="${e[0]}">${e[1]}</option>`).join("")}</select></div><div class="hm"><p class="hyk">Harita yükleniyor</p></div>`;
 try{[OYR,PYJ]=await Promise.all([OYR||getir("olay-yer.json"),PYJ||getir("peygamber-yer.json")]);const k=ic.querySelector(".hm");if(!k||gorunum!="harita")return;hkapat();
  const m=await HM.haritaKur(k,{olaylar:HM.olaylariHazirla(V.olay,OYR),peygamberYerleri:PYJ,adlar:V.ad,donem:"",secili:sec,olaySec:i=>git(i),peygamberSec:i=>goster("yol",i),kok:"harita/"});if(gorunum!="harita"||!k.isConnected)return m.kapat();HH=m;k.querySelector(".hyk")?.remove()}
 catch(e){console.error(e);ic.querySelector(".hm").innerHTML=HATA("Harita")}};
function atlas(a,x){goster(a,x)}
const cizAra=(a,x)=>{hkapat();ic.classList.toggle("hrt",a=="harita");
 if(a=="ara"){ic.innerHTML=`<div class="pad"><h2 style="margin-bottom:16px">Atlasta ara</h2><input id="q" type="search" aria-label="Atlasta ara" placeholder="Olay, kişi, yer ya da ayet" autocomplete="off"><button class="dugme" data-a="kisi">Kişi dizini: ${KL.length} kişi</button><div id="sonuc" aria-live="polite"></div><h4>Atlasın öteki sayfaları</h4><div class="pl diger">${[["ders","Dersler","Yûsuf ve Kasas sureleri, sahne sahne"],["onceki","Önceki dinlerde","Aynı kıssalar Tevrat’ta ve İncil’de"],["dunya","Aynı yıllarda dünya","Bizans, Sâsânî, Habeşistan ve Çin"],["tablo","Kim ne anlatıyor","Hangi olay hangi kitapta geçiyor"],["kaynak","Eserler ve yayınlar","Kullanılan bütün kitaplar"],["gelisme","Gelişmeler","Siteye eklenen her adım"],["mimari","Atlas nasıl kurulu","Bir olayı kaynağına kadar izleyin"],["hakkinda","Kaynaklar ve yöntem","Metinlerin kaynağı, izinler ve kurallar"]].map(z=>`<button data-a="${z[0]}"><b>${z[1]}</b><span>${z[2]}</span></button>`).join("")}</div></div>`;$("q").value=sorgu;araCiz();if(innerWidth>820)$("q").focus()}
 else if(a=="kisi")kisiCiz(x);else if(a=="kaynak")kaynakCiz();else if(a=="ayet")ayetCiz(x);else if(a=="dunya")dunyaCiz();else if(a=="tablo")tabloCiz();else if(a=="mimari")mimariCiz(x);else if(a=="ders")dersCiz(x);else if(a=="gelisme")gelismeCiz();else if(a=="hakkinda")ic.innerHTML=$("hakkinda").innerHTML;else harita(x)};
ic.addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;const d=b.dataset;
 if(d.ayt)goster("ayet",d.ayt);else if(d.th){tabH=d.th=="1";tabloCiz()}else if("yenile"in d){const[v,x]=adres.split("/");adres="";goster(v,x,1)}else if(d.a=="onceki"){apm="arka";goster("yol","musa")}else if(d.a)goster(d.a);else if("kt"in d){kt=d.kt;const y=scrollY;kaynakCiz().then(()=>scrollTo({top:y,behavior:"instant"}))}else if(d.git)git(d.git);else if(d.k)goster("kisi",d.k);else if(d.yol)goster("yol",d.yol);else if(d.su)goster("sure",d.su);else if("daha"in d){gos+=400;araCiz()}
 });
ic.addEventListener("input",e=>{if(e.target.id=="q"){sorgu=e.target.value;gos=40;araCiz()}});
ic.addEventListener("change",e=>{if(e.target.id=="hd")HH?.guncelle({donem:e.target.value})});

//@@YOL@@
// dönem çubuğu
const bolum=[...document.querySelectorAll("#ana section")];let sonD="",bekle=0;
const izle=()=>{bekle=0;const c=innerHeight*.35,s=bolum.find(s=>{const r=s.getBoundingClientRect();return!s.hidden&&r.top<=c&&r.bottom>c})?.id||"";if(s==sonD)return;sonD=s;
 document.querySelectorAll("#donem button").forEach(a=>a.dataset.ev==s?(a.setAttribute("aria-current","true"),$("donem").scrollTo({left:a.offsetLeft-60})):a.removeAttribute("aria-current"))};
addEventListener("scroll",()=>bekle||=requestAnimationFrame(izle),{passive:true});new ResizeObserver(()=>bekle||=requestAnimationFrame(izle)).observe($("ana"));izle();
}
let r=7;const rs=()=>(r=r*16807%2147483647)/2147483647;
