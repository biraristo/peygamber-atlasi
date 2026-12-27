// Kıssanın sahneleri edebî bir bölümlemedir. Coğrafi rota üretmez.
const yusufId='012-003-111-yusuf';
const dersLink=n=>ln('ders/'+n,'Yûsuf · Rüyadan kavuşmaya','Ders görünümü   /   12 sahne   ·   111 ayet');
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
function ders(n){
 if(!Number.isInteger(n)||n<1||n>111)throw Error('Ayet aralık dışında');
 const k='12:'+n,r=D.ayet[k],t=r.notlar.find(v=>v.tur==='yakın okuma');
 const j=D.sahne.findIndex(x=>n>=+x.bas&&n<=+x.son),x=D.sahne[j],num=i=>String(i+1).padStart(2,'0');
 const aralik=x=>x.bas+'–'+x.son;
 $('sahne').innerHTML='<div class="gece"><div><div class="over">Kıssa ve siyer &nbsp; / &nbsp; 12. sûre</div><h2>Yûsuf</h2><p>Rüyadan kavuşmaya</p></div></div>'+
 '<div class="dizin"><div class="bolum"><span>Sahne dizini</span><small>12 sahne &nbsp; · &nbsp; 111 ayet</small></div>'+
 '<div class="sahneler">'+D.sahne.map((a,i)=>'<a href="#ders/'+a.bas+'" '+(j===i?'aria-current="step"':'')+'><em>'+num(i)+'</em><span>'+esc(a.ad)+'<small>Ayet '+aralik(a)+'</small></span></a>').join('')+'</div>'+
 '<div class="iz"><span>Gömleğin izini sür</span>'+[18,25,93].map((m,i)=>chip('ders/'+m,['Kan','Yırtık','Müjde'][i]+' · '+m,m===n)).join('')+'</div></div>';
 let jump=Array.from({length:x.son-x.bas+1},(_,i)=>i+Number(x.bas)).map(i=>chip('ders/'+i,i,i===n)).join('');
 return '<div class="bolum"><div class="over">Sahne '+num(j)+' / 12 &nbsp; · &nbsp; '+esc(x.ad)+'</div><button id="yazdir">Yazdır</button></div>'+
 '<div class="mobilDers"><select id="secDers" aria-label="Sahne seç">'+D.sahne.map((a,i)=>opt(a.bas,num(i)+' · '+a.ad)).join('')+'</select></div>'+
 '<div class="ayetler">'+jump+'</div>'+small('Yûsuf sûresi   /   '+n+'. ayet')+'<h1>'+esc(t.konu)+'</h1>'+
 '<div class="ar" lang="ar">'+esc(r.metin)+'</div>'+p(t.inceleme)+
 '<div class="ileri">'+(n>1?chip('ders/'+(n-1),'← Önceki'):'')+(n<111?chip('ders/'+(n+1),'Sonraki →',true):chip('ders/1','Başa dön',true))+'</div>'+
 '<div class="sor"><b>Sınıfta tartışın</b>'+p(x.soru)+'</div>'+
 '<h3>Birlikte okuyun</h3>'+D.birlikte[k].map(z=>ln('ders/'+z.split(':')[1],D.ayet[z].notlar[0].konu,ref(z))).join('')+
 '<h3>Kıssa ve siyer</h3>'+
 p('Sa‘d b. Ebû Vakkās’a dayandırılan bir haberde dinleyenlerin Hz. Muhammed’den bir kıssa istedikleri anlatılır. Derveze bu açıklamaya itiraz eder. Rivayet, neden Yûsuf’un seçildiğini açıklamaz.')+
 detail('Yûsuf 3 ve rivayet · '+tr(D.b['BG-yusuf-0008'].guven)+' güven',p(D.b['BG-yusuf-0008'].gerekce)+p(D.b['BG-yusuf-0008'].rakip_aciklama)+olayLink('O-kissa-istegi'))+
 ln('s/'+yusufId,'Kıssa anlatma isteği','Rivayet, itiraz ve tarih aralığı')+
 chip('a/'+k,'Ayetin bütün kayıtları')+chip('p/'+yusufId,'Pasaj')+
 small('Okuma notu · '+t.dayanak+' · Bu metin meal değildir.')+kaynakBag(k);
}
function dosyaDurum(i,bb){
 let olay=bb.filter(k=>D.b[k].olay_id),yakin=bb.filter(k=>D.b[k].dayanak==='mufessir'&&D.grup[k]===2);
 return detail('Pasaj denetimi · '+(D.ikinci.includes(i)?'İkinci tur örnekleminde':'İkinci tur bekliyor'),
   p(bb.length+' iddia içinde '+olay.length+' olay bağlantısı incelendi. Bunların '+olay.filter(k=>D.b[k].sonuc==='ayakta').length+' tanesi için destek kaydı var.')+
   (yakin.length?small('Tam iki kaynak kümesine dayanan müfessir yorumları · '+yakin.join(', ')):'')+
   small('Otomatik sayım. Kümeler ortak kaynaktan aktarımları birleştirir. Sayı, rivayet sıhhati veya bağımsız uzman görüşü göstermez.'));
}
