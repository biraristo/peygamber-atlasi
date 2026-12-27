// Üç arşivin kimlikleri farklıdır. Yalnız kayıtlı bağlar üzerinden geçiş ver.
const filtreHafiza={};
const belgeAd={coklu:'Birden çok kaynak',tek:'Tek haber',zayif:'Zayıf aktarım',tartismali:'Tartışmalı'};
const ekBag={};
function ekSatir(i){
 const x=D.ekOlay[i];
 return ln('ek/'+i,x.ad,[x.yil,x.yer].filter(Boolean).join(' · '));
}
function ekOlay(i){
 const x=D.ekOlay[i];
 onMap(x.harita);
 return title('Ek siyer olayı · '+x.yil,x.ad)+p(x.anl)+
 small('Yer kaydı · '+x.yer)+locations(x.harita)+
 small(x.harita.length?'İşaret, kaynakta adı geçen yeri veya şehri gösterir. Olayın tam noktasını vermez.':'Bu yer için haritada güvenilir bir eşleme yok.')+
 note('<b>'+esc(belgeAd[x.belge])+'</b>'+small('Kaynak taramasının değerlendirmesi. Eserler aynı haberi aktarabilir.')+p(x.nb))+
 p(x.dt)+
 (x.ayet_baglari||[]).map(b=>'<h3>Ayetle ilişki</h3>'+p(b.aciklama)+aylinks(b.adres)).join('')+
 '<h3>Kaynaklar</h3>'+x.kay.map(p).join('')+
 x.kaynak.map(t=>detail((t.ad||D.eser[t.eser].ad)+' · '+t.yer,p(t.ne)+small(t.ayrilik)+small('İlgili bölümden kısmi okuma'))).join('')+
 chip('ekler','Ek olaylara dön')+chip('siyer','Siyer');
}
function inisNotu(k){
 const rows=D.inis.ayetler[k];
 if(!rows)return D.inis.eksik.includes(k)?small('İniş taramasında bu ayet için ayrı not seçilmedi. Bu, rivayet bulunmadığı anlamına gelmez.'):'';
 return '<h3>İniş rivayetleri · '+rows.length+'</h3>'+
 small('Mevsûat üzerinden hazırlanmış ikincil özetler. Metin eşleşmesi, rivayetin doğruluğunu veya iniş sebebini tek başına kanıtlamaz.')+
 rows.map(r=>{
  const e=D.inis.eserler[r.eser];
  return detail((r.kok||e.yazar)+' · '+(r.sihhat||'Hüküm belirtilmemiş'),
   p(r.ne)+small(e.yazar+' · '+e.ad+' · '+r.yer)+
   small(r.sihhat_notu||'Ayrı bir sıhhat notu bulunmuyor.')+
   small(r.dogrulama==='ayni-metin-ve-ravi'?'Eşleşen metnin yanında isim de bulundu.':'Metin eşleşti. İsim ayrıca doğrulanmadı.')+
   detail('Metin karşılıkları',r.kitaplar.map(v=>small(D.inis.eserler[v.eser].ad+' · '+v.yer)).join(''))+
   ext('https://tafsir.app/mathoor/'+k.replace(':','/'),'Mevsûat · '+r.rivayet));
 }).join('')+chip('inis','Rivayet dizini');
}
function ekOkuma(i){
 const rows=D.ekKaynak.olaylar[i];
 if(!rows)return '';
 return '<h3>Hadis, tefsir ve araştırma · '+rows.length+'</h3>'+
 small('Aynı haber farklı kitaplarda tekrarlanabilir. Açıklamalar yalnızca incelenen kısımları kapsar.')+
 rows.map(t=>{
  const e=D.ekKaynak.eserler[t.eser];
  return detail(t.tur+' · '+e.yazar+' · '+e.ad,
   small([t.okuma==='ikincil'?'İkincil aktarım':'Kısmi okuma',t.okunan,t.yer].filter(Boolean).join(' · '))+
   p(t.ne)+(t.ayrilik?note(p(t.ayrilik)):'')+small([t.kok,t.kok_notu].filter(Boolean).join(' · '))+ext(e.adres,e.ad));
 }).join('');
}
function dizinSatirlari(tip){
 if(tip==='ekler')return pairs(D.ekOlay).map(([i,x])=>[i,[x.belge,x.harita.length?'yerli':'yersiz'],fold([x.ad,x.yil,x.yer,x.anl,...x.ki].join(' ')),ekSatir(i)]);
 if(tip==='inis')return keys(D.ayet).filter(k=>D.inis.ayetler[k]).map(k=>{
  const rs=D.inis.ayetler[k],s=k.split(':')[0];
  return [k,s,fold([k,ref(k),...rs.flatMap(x=>[x.ne,x.kok,x.sihhat,D.inis.eserler[x.eser].ad])].join(' ')),
    ln('a/'+k,ref(k)+' · '+rs.length+' kayıt',rs[0].ne.slice(0,88)+(rs[0].ne.length>88?'…':''))];
 });
 return pairs(D.ekKaynak.olaylar).map(([i,rs])=>{
  const baslik=D.siyer[i]?.[0]?.ne||rs[0].ne;
  return [i,unique(rs.map(x=>x.tur)),fold([i,...rs.flatMap(x=>[x.ne,x.kok,D.ekKaynak.eserler[x.eser].yazar,D.ekKaynak.eserler[x.eser].ad])].join(' ')),
   ln('f/'+i,i+' · '+rs.length+' kayıt',baslik.slice(0,90)+(baslik.length>90?'…':''))];
 });
}
function dizinSayfa(tip){
 const bilgiler={
  ekler:['Ek siyer olayları','256 olay · Kaynak dizisindeki sıra korunur.','Yer, kişi veya olay'],
  inis:['İniş rivayetleri','748 ayet · 1.343 ikincil not. Aynı kökten gelenler ayrı tanık sayılmaz.','Ayet, aktaran veya ifade'],
  eserler:['Olay kaynakları','424 olay kodu · 234 eser · 1.896 kayıt. Kodun yanındaki kısa metin bir okuma örneğidir.','Olay kodu, yazar veya eser']
 }[tip];
 return title('Araştırma dizini',bilgiler[0])+small(bilgiler[1])+
 '<div class="ekliste"><input type="search" id="dAra" aria-label="'+bilgiler[2]+'" placeholder="'+bilgiler[2]+'"><select aria-label="Dizini süz" id="dFiltre"></select></div><div id="dSonuc"></div>';
}
function dizinBaslat(tip){
 const rows=dizinSatirlari(tip),secim=$('dFiltre'),q=$('dAra');
 const etiket=tip==='inis'?Object.fromEntries(unique(rows.map(r=>r[1])).map(s=>[s,V.adi[s].tr])):tip==='ekler'?{...belgeAd,yerli:'Haritada işaretli',yersiz:'İşaret yok'}:Object.fromEntries(unique(rows.flatMap(r=>r[1])).map(t=>[t,t]));
 secim.innerHTML=opt('','Tümü')+sec(etiket,opt);
 const eski=filtreHafiza[tip];
 if(eski){q.value=eski.ara;secim.value=eski.filtre}
 const yenile=()=>{
  filtreHafiza[tip]={ara:q.value,filtre:secim.value};
  const s=fold(q.value.trim()),f=secim.value;
  const xs=rows.filter(([i,t,m])=>(!f||[t].flat().includes(f))&&m.includes(s));
  $('dSonuc').innerHTML=small(xs.length+' sonuç')+xs.map(r=>r[3]).join('');
  if(tip==='ekler'){
   onMap(xs.flatMap(r=>D.ekOlay[r[0]].harita));
   fit();
   $('durum').textContent=selected.length+' yer işareti';
  }
 };
 q.oninput=secim.onchange=yenile;yenile();
}
