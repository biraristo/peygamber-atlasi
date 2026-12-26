# Mevsûa dipnotlarında doğrulanan senet hükümlerini rivayet satırlarına işler (27 satır), 42:51'in ilk söyleyenini düzeltir
import glob
Z="İyi ya da hasen: İbn Hacer (Fethu'l-bârî 7/332, el-Ucâb 1/351). Zayıf: Elbânî (Zaîfu Süneni Ebî Dâvûd 524), râvi Muhammed b. Ebû Muhammed tanınmıyor"
H={f'R-kissa-{n:04d}':('ihtilafli',Z) for n in (3,11,13,14,41,42,48,79,80)}
H.update({
'R-kissa-0037':('sahih',"Hâkim (Müstedrek 2/78-79) ve Zehebî; İbn Hacer de övüyor"),
'R-kissa-0091':('sahih',"Hâkim (Müstedrek 3/469) ve Zehebî; Süyûtî"),
'R-kissa-0008':('zayif',"Mevsûatü't-tefsîri'l-me'sûr hazırlayanları: mu'dal (iki râvi atlanmış)"),
'R-kissa-0016':('zayif',"Süyûtî (Lübâbü'n-nükūl s. 90): mürsel (sahabi atlanmış)"),
'R-kissa-0018':('zayif',"İbn Hacer (Fethu'l-bârî 6/4): mürsel (sahabi atlanmış)"),
'R-kissa-0043':('zayif',"Mevsûatü't-tefsîri'l-me'sûr hazırlayanları: Avfî yolu zayıf, ama aykırı bir şey içermedikçe kullanılabilir"),
'R-kissa-0002':('sahih',"İbn Hacer (el-Ucâb 1/256): Mücâhid'in Selmân'dan aktardığı biçim için; Süddî'nin anlatımı için hüküm yok"),
'R-kissa-0019':('zayif',"Mevsûatü't-tefsîri'l-me'sûr hazırlayanları: Atâ el-Horasânî sahabilerle görüşmemiş"),
'R-kissa-0072':('zayif',"Mevsûatü't-tefsîri'l-me'sûr hazırlayanları: Kelbî çok zayıf, Leys b. Ebû Süleym zayıf"),
'R-kissa-0086':('ihtilafli',"Heysemî (Mecmau'z-zevâid 5/124): bir yolunun râvileri güvenilir. Elbânî (es-Sahîha 7/1735): râvi Velîd b. Müslim yüzünden kusurlu"),
'R-musa-0014':('zayif',"Heysemî (Mecmau'z-zevâid 6/78): râvi Abdülazîz b. İmrân zayıf"),
'R-tarih-0005':('ihtilafli',"Sahih: Hâkim (Müstedrek 4/165). Kusurlu: Zehebî, râvi Yahyâ eş-Şecerî aykırı rivayetler aktarıyor"),
'R-tarih-0006':('zayif',"Müsned'i yayına hazırlayanlar (1/262)"),
'R-tarih-0010':('hasen',"Mevsûatü't-tefsîri'l-me'sûr hazırlayanları: senedi iyi"),
})
n=0
for d in sorted(glob.glob('veri/kayit/0*.txt')):
    S=open(d,encoding='utf-8').read().split('\n')
    for i,l in enumerate(S):
        if not l.startswith('R|'): continue
        f=l.split('|')
        if f[1] in H:
            assert f[7]=='hukum-bulunamadi' and f[8]=='',(f[1],f[7],f[8])
            f[7],f[8]=H[f[1]]; n+=1
        if f[1]=='R-kissa-0030':
            print(f[4:]); f[4]="Mukātil b. Süleyman (ö. 150); Nakkāş (ö. 351) da aktarır"
        if f[1]=='R-kissa-0090' and 'Heysemî' not in f[11]:
            f[11]=(f[11]+'; ' if f[11] else '')+"Tirmizî garîb der, Heysemî râvilerini güvenilir bulur; açık hüküm yok"
        S[i]='|'.join(f)
    open(d,'w',encoding='utf-8').write('\n'.join(S))
print(n,'hüküm işlendi, beklenen',len(H))
