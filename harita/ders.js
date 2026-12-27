// Ders sırası coğrafi bir güzergâh veya yeni bir tarih önerisi değildir.
const konular={
 '12':{ad:'Yûsuf',alt:'Rüyadan kavuşmaya',pasaj:'012-003-111-yusuf',iz:'Gömleğin izini sür',bag:[[18,'Kan'],[25,'Yırtık'],[93,'Müjde']]},
 '28':{ad:'Mûsâ',alt:'Medyen’den Kārûn’a',pasaj:'028-003-046-musa',diger:[[47,51,'028-047-051-musa'],[76,82,'028-076-082-musa']],iz:'Suyun izini sür',bag:[[7,'Bebek'],[23,'Medyen'],[40,'Firavun']]}
};
const dersYol=(s,n)=>'ders/'+(s==='12'?'':s+':')+n;
function dersAdres(code){
 const m=/^(?:(\d+):)?([1-9]\d*)$/.exec(code);
 if(!m)return null;
 const s=m[1]||'12',n=Number(m[2]),rows=D.dersler[s];
 return rows&&n<=Number(rows.at(-1).son)?{s,n,rows}:null;
}
function dersLink(n,s='12'){
 const r=konular[s],rows=D.dersler[s];
 return ln(dersYol(s,n),r.ad+' · '+r.alt,V.adi[s].tr+'   /   '+rows.length+' sahne   ·   '+rows.at(-1).son+' ayet');
}
const dersler=()=>dersLink(23,'28')+dersLink(4);
function kaynakBag(k){
 let [s,i]=k.split(':');
 return ext('https://kuran.diyanet.gov.tr/kuran?ayet='+i+'&mode=tefsir&sure='+s,'Diyanet · Meal ve tefsir');
}
function sozKimin(k){
 return (D.nispet[k]||[]).map(t=>detail('Söz kime ait? · '+t.karsilik,
   p(t.sinir)+small(t.tanik_id+' · '+(t.kitap?'Q'+t.kitap+' · ':'')+t.yer)+
   ext('https://tafsir.app/mathoor/'+k.replace(':','/'),'Derlemedeki yeri'))).join('');
}
function izler(k){
 let r=D.ayet[k],[kitap,tek,ortak]=r.izler;
 let bs=r.b.map(i=>D.b[i]).filter(b=>b.olay_id);
 return detail('Araştırma durumu · '+r.durum,
   p(kitap+' eserde başlık kaydı var. Tarama, yalnız bu ayeti gösteren başlıklarda '+tek+', birden çok ayeti gösterenlerde '+ortak+' iz buldu.')+
   small('Başlıklar ve kalıp eşleşmeleri otomatik taranır. Metinlerin tamamı okunmuş sayılmaz.')+
   (bs.length?'<h3>Olay iddiaları</h3>'+bs.map(b=>ln('o/'+b.olay_id,D.olay[b.olay_id].ad,tr(b.sonuc)+' · '+b.kapsam+' · '+D.ad[D.ps[b.pasaj_id].peygamber])).join(''):'')+
   small('Takvim kaydı '+r.t.length+' · Farklı tarih önerisi '+r.ayri.length+' · Kıssa bölümü '+r.p.length));
}
function siyerDersi(s){
 if(s==='28')return p('Mûsâ’nın şehirden çıkışı ile Hz. Muhammed’in yurduna dönüşü arasında nasıl bir bağ kurulabilir? 7 ve 85. ayetlerdeki geri dönüş vaadini karşılaştırın.')+
  aylinks(['28:7','28:21','28:85'])+
  note(p('Bikāî iki anlatı arasında bağ kurar. Hicret yolculuğu hakkındaki rivayet ise 85. ayete ilişkindir. İlk 46 ayetin bu olay üzerine indiği gösterilemedi.'))+
  p('47–88 arasında Mekkelilerin Mûsâ hakkındaki itirazı ile Kārûn örneği öne çıkar. İbn Âşûr Kārûn’u Mekke’nin varlıklı önderlerine örnek sayar.')+
  ['BG-musa-0141','BG-musa-0142','BG-musa-0143','BG-musa-0144','BG-musa-0145','BG-musa-0146'].map(bag).join('');
 return p('Sa‘d b. Ebû Vakkās’a dayandırılan bir haberde dinleyenlerin Hz. Muhammed’den bir kıssa istedikleri anlatılır. Derveze bu açıklamaya itiraz eder. Rivayet, neden Yûsuf’un seçildiğini açıklamaz.')+
  bag('BG-yusuf-0008');
}
function ders(code){
 const a=dersAdres(String(code));
 if(!a)throw Error('Ders aralık dışında');
 const {s,n,rows}=a,k=s+':'+n,r=D.ayet[k],t=r.notlar.find(v=>v.tur==='yakın okuma');
 const meta=konular[s],son=+rows.at(-1).son,num=i=>String(i+1).padStart(2,'0');
 const pasaj=(meta.diger||[]).find(v=>n>=v[0]&&n<=v[1])?.[2]||meta.pasaj;
 const j=rows.findIndex(x=>n>=+x.bas&&n<=+x.son),x=rows[j];
 const git=i=>dersYol(s,i),aralik=x=>x.bas===x.son?x.bas:x.bas+'–'+x.son;
 const harita=locations(byPlace[k]||[]);
 $('sahne').innerHTML='<div class="gece sure'+s+'"><div><div class="over">Kıssa ve siyer &nbsp; / &nbsp; '+esc(V.adi[s].tr)+' sûresi</div><h2>'+meta.ad+'</h2><p>'+meta.alt+'</p></div></div>'+
 '<div class="dizin"><div class="bolum"><span>Sahne dizini</span><small>'+rows.length+' sahne &nbsp; · &nbsp; '+son+' ayet</small></div>'+
 '<div class="sahneler">'+rows.map((v,i)=>'<a href="#'+git(v.bas)+'" '+(j===i?'aria-current="step"':'')+'><em>'+num(i)+'</em><span>'+esc(v.ad)+'<small>Ayet '+aralik(v)+'</small></span></a>').join('')+'</div>'+
 '<div class="iz"><span>'+meta.iz+'</span>'+meta.bag.map(([m,txt])=>chip(git(m),txt+' · '+m,m===n)).join('')+'</div></div>';
 const jump=Array.from({length:x.son-x.bas+1},(_,i)=>i+Number(x.bas)).map(i=>chip(git(i),i,i===n)).join('');
 const diger=D.birlikte[k].map(z=>{
   const b=dersAdres(z),v=D.ayet[z];
   const link=b?dersYol(b.s,b.n):'a/'+z;
   return detail(ref(z)+(v.notlar.length?' · '+v.notlar[0].konu:''),
     '<div class="ar" lang="ar">'+esc(v.metin)+'</div>'+p(v.notlar[0]?.inceleme)+chip(link,b?'Derse geç':'Ayet kartı')+kaynakBag(z));
 }).join('');
 return '<div class="bolum"><div class="over">Sahne '+num(j)+' / '+rows.length+' &nbsp; · &nbsp; '+esc(x.ad)+'</div><button id="yazdir">Yazdır</button></div>'+
 '<div class="mobilDers"><select id="secDers" aria-label="Sahne seç">'+rows.map((a,i)=>opt(a.bas,num(i)+' · '+a.ad)).join('')+'</select></div>'+
 '<div class="ayetler">'+jump+'</div>'+small(V.adi[s].tr+' sûresi   /   '+n+'. ayet')+'<h1>'+esc(t.konu)+'</h1>'+
 '<div class="ar" lang="ar">'+esc(r.metin)+'</div>'+p(t.inceleme)+
 '<div class="ileri">'+(n>1?chip(git(n-1),'← Önceki'):'')+(n<son?chip(git(n+1),'Sonraki →',true):chip(git(1),'Başa dön',true))+harita+'</div>'+
 '<div class="sor"><b>Sınıfta tartışın</b>'+p(x.soru)+'</div>'+
 '<h3>Birlikte okuyun</h3>'+diger+
 '<h3>Kıssa ve siyer</h3>'+siyerDersi(s)+ln('s/'+pasaj,'Tarih aralığı ve rivayetler','Siyerle karşılaştır')+
 chip('a/'+k,'Ayetin bütün kayıtları')+chip('p/'+pasaj,'Pasaj')+
 small('Okuma notu · '+t.dayanak+' · Bu metin meal değildir.')+kaynakBag(k);
}
function dosyaDurum(i,bb){
 let olay=bb.filter(k=>D.b[k].olay_id),yakin=bb.filter(k=>D.b[k].dayanak==='mufessir'&&D.grup[k]===2);
 return detail('Pasaj denetimi · '+(D.ikinci.includes(i)?'İkinci tur örnekleminde':'İkinci tur bekliyor'),
   p(bb.length+' iddia içinde '+olay.length+' olay bağlantısı incelendi. Bunların '+olay.filter(k=>D.b[k].sonuc==='ayakta').length+' tanesi için destek kaydı var.')+
   (yakin.length?small('Tam iki kaynak kümesine dayanan müfessir yorumları · '+yakin.join(', ')):'')+
   small('Otomatik sayım. Kümeler ortak kaynaktan aktarımları birleştirir. Sayı, rivayet sıhhati veya bağımsız uzman görüşü göstermez.'));
}
