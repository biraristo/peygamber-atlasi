"""Mûsâ ve İbrâhim: komşu ayet taramasında bulunan rivayetleri ve hadisçilerin zincir hükümlerini işler.

Önce derveze_ekle.py çalışmış olmalı. Tekrar çalıştırılabilir. Kullanım: python3 zincir_duzelt.py <veri klasörü>
"""
import csv, os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, "/root/is")
from pt import tanik
V, GUN = sys.argv[1], "2026-12-26"


def oku(ad):
    with open(os.path.join(V, ad), encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def yaz(ad, sutunlar, satirlar):
    with open(os.path.join(V, ad), "w", encoding="utf-8", newline="") as f:
        y = csv.DictWriter(f, sutunlar, lineterminator="\n")
        y.writeheader()
        y.writerows(satirlar)


def ekle(ad, anahtar, yeni):
    s, r = oku(ad)
    k = {y[anahtar] for y in yeni}
    for y in yeni:
        assert set(y) <= set(s), set(y) - set(s)
    yaz(ad, s, [x for x in r if x[anahtar] not in k] + [{**dict.fromkeys(s, ""), **y} for y in yeni])


ZINCIR = "İyi ya da hasen: İbn Hacer (el-Ucâb 1/351; 3:12 için Fethu'l-bârî 7/332), Süyûtî (el-İtkān 6/2336). Zayıf: Elbânî (Zaîfu Süneni Ebî Dâvûd 524), çünkü râvi Muhammed b. Ebû Muhammed tanınmıyor"
SOYLEYEN = "İbn Abbas (İbn İshak, Muhammed b. Ebû Muhammed yoluyla)"


def riv(no, ozet, asil, soyleyen=SOYLEYEN, tabaka="tanik-olmayan-sahabi", isnad="kesintisiz", sihhat="ihtilafli", hukum=ZINCIR, uyum="uyumlu", olay="", nt=""):
    return {"rivayet_id": f"R-sistem-{no:04d}", "ozet": ozet, "asil_metin": asil, "ilk_soyleyen": soyleyen, "tabaka": tabaka, "isnad": isnad, "sihhat": sihhat,
            "hukmu_veren": hukum, "kalip": "olay-uzerine-indi", "olay_id": olay, "siyak_uyumu": uyum, "tarih_celiskisi": "yok", "not": nt}


ekle("siyer_olaylari.sistem.csv", "olay_id", [dict(olay_id="O-kaynuka-uyari", ad="Bedir'den sonra Kaynukā çarşısında Yahudilere uyarı", en_erken=624, en_gec=624,
     anlatim="Peygamber Bedir'den dönünce Medine Yahudilerini Kaynukā çarşısında toplayıp 'Kureyş'in başına gelen sizin de başınıza gelmeden Müslüman olun' dedi. Kaynukāoğulları aynı yıl Medine'den çıkarıldı.",
     tarih_dayanagi="karisik", kaynaklar="mevsuat-mesur", guven="orta"),
    dict(olay_id="O-yahudi-konusmalari", ad="Medine Yahudilerinin Peygamber'le konuşmaları", en_erken=622, en_gec=627,
         anlatim="İbn İshak'ın tek bir zincirle derlediği kısa konuşmalar: adı verilen Yahudiler bir söz söyler, bir ayet iner. Hiçbirinin yılı verilmez. Üst sınır, Kurayza'dan sonra Medine'de büyük bir Yahudi topluluğu kalmamasından gelir.",
         tarih_dayanagi="karisik", kaynaklar="mevsuat-mesur", guven="dusuk"),
    dict(olay_id="O-en-sevgili-is", ad="Sahabenin 'Allah'a en sevgili iş hangisi?' konuşması", en_erken=622, en_gec=629,
         anlatim="Abdullah b. Selâm'ın da içinde olduğu birkaç sahabi konuşur, Saf suresi iner. Yıl verilmez; aralık surenin sıralamalardaki yerinden gelir.",
         tarih_dayanagi="karisik", kaynaklar="mevsuat-mesur", guven="orta")])
ekle("rivayetler.sistem.csv", "rivayet_id", [
    riv(12, "Peygamber Bedir'den sonra Yahudileri Kaynukā çarşısında topladı; 'Savaş bilmeyen Kureyş'i yendin diye övünme' dediler, 3:12-13 indi", "جمع اليهود في سوق بني قينقاع … فأنزل الله: ﴿قل للذين كفروا ستغلبون﴾ إلى قوله: ﴿لأولي الأبصار﴾", olay="O-kaynuka-uyari",
        nt="Ebû Dâvûd 3001. Aynı haber Âsım b. Ömer b. Katâde'den ve İkrime'den de gelir; ikisi sahabiye ulaşmaz"),
    riv(13, "Finhâs Bedir günü 'Muhammed savaş bilmeyen Kureyş'i yendi diye aldanmasın' dedi, 3:12 indi", "قال فنحاص اليهودي في يوم بدر", "İkrime", "tabii", "kesik", "hukum-bulunamadi", "", olay="O-bedir", nt="Taberî ve İbnü'l-Münzir"),
    riv(14, "Peygamber İbn Sûriyâ ile Ka'b b. Esed'i İslam'a çağırdı, 'Bunu bilmiyoruz' dediler, 4:47 indi", "كلم رسول الله ﷺ رؤساء من أحبار يهود", nt="Beyhakī, Delâil 2/534; Taberî"),
    riv(15, "Râfi' b. Hârise ve arkadaşları 'Tevrat'a inandığını söylemiyor musun?' dedi, sonra 'Biz elimizdekini tutarız' diye reddetti; 5:68 indi", "قالوا: فإنا نأخذ بما في أيدينا … فأنزل الله فيهم", nt="Taberî 8/572"),
    riv(16, "Râfi' b. Hureymile ile Vehb b. Zeyd 'Bize gökten okuyacağımız bir kitap indir' dedi, 2:108 indi", "ائتنا بكتاب تنزله علينا من السماء نقرؤه", uyum="tartismali", nt="Taberî 2/409; İbn Ebû Hâtim 1074. Ayetin 'elçinize' sözü müminlere daha uygundur"),
    riv(17, "Bir adam 'Keşke kefaretlerimiz İsrâiloğulları'nınki gibi olsa' dedi, 2:108 indi", "لو كانت كفاراتنا ككفارات بني إسرائيل", "Ebü'l-Âliye", "tabii", "kesik", "zayif", "İbn Hacer, el-Ucâb 1/352: Ebü'l-Âliye'ye kadar sened güçlü; ondan öteye zincir kesik", nt="Taberî 2/409; İbn Ebû Hâtim 1076"),
    ])
s, r = oku("rivayetler.sistem.csv")
for x in r:
    if x["rivayet_id"] == "R-sistem-0009":
        x.update(sihhat="ihtilafli", hukmu_veren=ZINCIR, **{"not": "54. ayetin 'büyük bir hükümranlık' sözüne kadar kapsar. Aynı zincirle gelen bütün rivayetler aynı hükmü alır"})
yaz("rivayetler.sistem.csv", s, r)

B, S, DS, FG, K, Y, R = "bag", "sebep", "destekler", "farkli-gorus", "kendi", "yazarin-kendi-sozu", "rivayet"
A3 = "003-011-011-musa"
ekle("taniklar.sistem.csv", "tanik_id", tanik([
    (78, A3, "mevsuat", "3:12", "جمع اليهود في سوق بني قينقاع", "فأنزل الله: ﴿قل للذين كفروا ستغلبون﴾", "İbn Abbas: Peygamber Bedir'den dönünce Yahudileri Kaynukā çarşısında topladı, 'Kureyş'in başına gelen sizin de başınıza gelmeden Müslüman olun' dedi. 'Savaş bilmeyen birkaç Kureyşliyi öldürdün diye aldanma' dediler; 'İnkâr edenlere de ki: Yenileceksiniz' indi", S, DS, "R-sistem-0012", R, "12-13. ayetler için; Ebû Dâvûd 3001"),
    (79, A3, "mevsuat", "3:12", "قال فنحاص اليهودي في يوم بدر", "فنزلت هذه الآية", "İkrime: Yahudi Finhâs Bedir günü 'Muhammed Kureyş'i yenip öldürdü diye aldanmasın, Kureyş savaşmayı bilmez' dedi, bu ayet indi", S, DS, "R-sistem-0013", R, "12. ayet için"),
    (80, A3, "taberi", "3:12", "فكل هذه الأخبار تنبئ", "هم اليهود", "Bütün bu haberler, 'Yenileceksiniz' sözünün Yahudilere söylendiğini bildirir", B, DS, K, Y, "Taberî'nin kendi tercihi"),
    (81, A3, "atiyye", "3:12", "وتظاهرت روايات بأن المراد", "يهود المدينة", "Kastedilenin Medine Yahudileri olduğunu birbirini destekleyen rivayetler söyler", B, DS, K, Y, "Önce sözün o çağın bütün inkârcılarını kapsadığını söyleyenleri anar"),
    (82, A3, "asur", "3:12", "والظاهر أن المراد بهم المشركون خاصة", "المشركون خاصة", "Görünen o ki kastedilen yalnız müşriklerdir", B, FG, K, Y, "Gerekçesi: Bedir'de iki katını görenler müşriklerdi. Yahudi rivayetlerini de aktarır"),
    (83, A3, "vahidi", "3:12", "واللفظ يحتمل الفريقين جميعا", "الفريقين جميعا", "Söz iki topluluğa da (Yahudilere ve Mekke müşriklerine) uyar", B, FG, K, Y, "Mukātil'in 'Mekke müşrikleri' dediğini de yazar"),
    (84, "004-047-047-musa", "mevsuat", "4:47", "كلم رسول الله", "آمنوا بما نزلنا﴾", "İbn Abbas: Peygamber Yahudi bilginlerinin önderleriyle konuştu, içlerinde İbn Sûriyâ ile Ka'b b. Esed vardı. 'Getirdiğimin gerçek olduğunu biliyorsunuz' dedi, 'Bilmiyoruz' dediler; 'Ey kitap verilenler, indirdiğimize inanın' indi", S, DS, "R-sistem-0014", R, ""),
    (85, "005-066-068-musa", "mevsuat", "5:68", "قالوا: فإنا نأخذ بما في أيدينا", "لستم على شيء", "İbn Abbas: Bir grup Yahudi 'Biz elimizdekini tutarız, doğru yol da gerçek de bizdedir; sana inanmayız' dedi. 'Ey Kitap ehli, Tevrat'ı uygulamadıkça tutunacak yeriniz yok' indi", S, DS, "R-sistem-0015", R, "68. ayet için"),
    (86, "002-108-108-musa", "mevsuat", "2:108", "قال رافع بن حريملة ووهب بن زيد", "نتبعك ونصدقك", "İbn Abbas: Râfi' b. Hureymile ile Vehb b. Zeyd Peygamber'e 'Bize gökten okuyacağımız bir kitap indir ya da ırmaklar akıt, sana uyalım' dedi", S, DS, "R-sistem-0016", R, ""),
    (87, "002-108-108-musa", "mevsuat", "2:108", "قال رجل: يا رسول الله، لو كانت كفاراتنا", "بني إسرائيل", "Ebü'l-Âliye: Bir adam 'Ey Allah'ın elçisi, kefaretlerimiz İsrâiloğulları'nınki gibi olsaydı' dedi", S, DS, "R-sistem-0017", R, ""),
    (88, "002-135-141-musa", "mevsuat", "2:135", "قال عبد الله بن صوريا", "تهتد", "İbn Abbas: Abdullah b. Sûriyâ Peygamber'e 'Doğru yol yalnız bizim üzerinde olduğumuzdur, bize uy ki doğru yolu bulasın' dedi", S, DS, "R-kissa-0080", R, "135. ayet için"),
    (89, "061-005-005-musa", "mevsuat", "61:2", "قعدنا نفر من أصحاب", "هكذا", "Abdullah b. Selâm: Birkaç sahabi oturup 'Allah'a en yakın işi bilsek yapardık' diye konuştuk. Saf suresi indi; Peygamber onu bize okudu", S, DS, "R-kissa-0037", R, "Hâkim, Zehebî ve İbn Hacer sahih sayar"),
    (90, "046-010-010-musa", "mevsuat", "46:10", "فخرجنا ونحن ثلاثة", "فأنزل الله", "Avf b. Mâlik: Yahudilerin yanından üç kişi çıktık: Peygamber, ben ve İbn Selâm. Bunun üzerine ayet indi", S, DS, "R-kissa-0091", R, "Hâkim, Zehebî ve Süyûtî sahih sayar"),
    ]))
ekle("tarihler.sistem.csv", "tarih_id", [
    dict(tarih_id="TR-046b-1", birim_id="B-046-b", durum="esas", en_erken=622, en_gec=632, dayanak_turu="sebep-rivayeti", kissa_icerigi_kullanildi="hayir", taniklar="T-sistem-0090;T-kissa-0383", guven="orta", kilit_tarihi=GUN,
         gerekce="Avf b. Mâlik olayın tanığıdır ve ayetin Abdullah b. Selâm Müslüman olunca indiğini açıkça söyler (sahih). Sa'd'ın Buhârî ve Müslim'deki sözü de aynı yöndedir. İkisi de surenin geri kalanını değil, yalnız 10. ayeti anlatır."),
    dict(tarih_id="TR-046b-2", birim_id="B-046-b", durum="rakip", en_erken=610, en_gec=622, dayanak_turu="siralama-uzlasisi", kissa_icerigi_kullanildi="kismen", taniklar="T-kissa-0381", destekleyen_soylar="rivayet-iskeleti;noldeke;muir;ayet-uzunlugu", guven="dusuk", kilit_tarihi=GUN,
         gerekce="Bütün listeler sureyi Mekke'ye koyar. Mesrûk ayetin de Mekke'de indiğini, tanığın Mûsâ olduğunu söyler; bir olay anlatmaz, surenin yerinden çıkarır."),
    ])

s, rows = oku("baglar.sistem.csv")
bag = {x["bag_id"]: x for x in rows}


def de(kimlik, tanik="", karsi="", **degisen):
    for alan, yeni in (("taniklar", tanik), ("karsi_taniklar", karsi)):
        eski = [x for x in bag[kimlik][alan].split(";") if x]
        for n in yeni.split():
            t = "T-sistem-%04d" % int(n[1:]) if n[0] == "s" else "T-yayin-%04d" % int(n[1:]) if n[0] == "y" else "T-okuma-%04d" % int(n)
            if t not in eski:
                eski.append(t)
        bag[kimlik][alan] = ";".join(eski)
    if degisen.get("sonuc") == "ayakta":
        degisen.setdefault("on_kayit", GUN)
    bag[kimlik].update(degisen)


TARTISMALI = " Zinciri tartışmalıdır: İbn Hacer ile Süyûtî iyi sayar, Elbânî tanınmayan bir râvi yüzünden zayıf sayar. Olayın yılı da bilinmiyor; bu yüzden güven düşük."
CURUTEN = "Aynı zincirin güvenilmez olduğu gösterilirse; bu zincire dayanan bütün bağlar birlikte düşer."
YILSIZ = "Olayın yılı yok; Medine'nin ilk beş yılının her zamanı olabilir."
ACIK = dict(sonuc="ayakta", guven="dusuk", yanlis_olur=CURUTEN, olay_id="O-yahudi-konusmalari", baska_donemler=YILSIZ)
# Zinciri tartışmalı olaylar: hepsine aynı ölçü uygulanır
de("BG-musa-0024", **ACIK, ayirt_edici_oge="'Tanıdıkları şey kendilerine gelince onu inkâr ettiler' (89).", gerekce="İbn Abbas'a bağlanan rivayet sözü ve ayeti açıkça eşler, 89. ayet de tanıdıkları şey gelince inkâr ettiklerini söyler." + TARTISMALI)
de("BG-musa-0073", **ACIK, ayirt_edici_oge="'Allah'a ve bize indirilene inandığımız için mi bizden hoşlanmıyorsunuz?' (59).", gerekce="Rivayet 59. ayet içindir; 60 onun devamıdır, Kurtubî de 60'ı katar." + TARTISMALI)
de("BG-musa-0217", karsi="936", **ACIK, ayirt_edici_oge="'Nûh'a … vahyettiğimiz gibi sana da vahyettik' (163), 'Allah Mûsâ ile konuştu' (164).", gerekce="Söz, Mûsâ'nın burada neden ayrıca anıldığını da açıklar (164)." + TARTISMALI + " Derveze rivayetin sahih kitaplarda bulunmadığını not eder.")
de("BG-ibrahim-0037", **ACIK, ayirt_edici_oge="'Nûh'a … vahyettiğimiz gibi sana da vahyettik' (163).", gerekce="Sözün anlamı ayete uyar." + TARTISMALI)
de("BG-ibrahim-0011", "s88", **ACIK, ayirt_edici_oge="'Yahudi ya da Hristiyan olun ki doğru yolu bulasınız' (135).", gerekce="Söz ayette aktarılanla aynıdır: 'Yahudi ya da Hristiyan olun ki doğru yolu bulasınız' (135)." + TARTISMALI)
de("BG-musa-0021", gerekce="Taberî, İbn İshak yoluyla İbn Abbas'tan verir; zinciri tartışmalıdır. Bağ ona değil, ayetin anlattığı davranışa dayanır: rivayet o davranışın Medine'de kime ait olduğunu söyler. Bakara hicretten sonra, Hudeybiye'den öncedir; beş sıralama soyu da böyle söyler ve kıble değişikliği (2:142-150) bunu destekler. Bağ bir yıl vermez, 'Medine'de Yahudilerle yüz yüze tartışma' dönemini gösterir.")
de("BG-ibrahim-0020", gerekce="Rivayetin sahnesi ayete tam uyar, zinciri tartışmalıdır. Asıl engel tarihtir: Necran heyetinin bilinen yılı (631) surenin tarihiyle uyuşmaz.")
de("BG-ibrahim-0030", gerekce="Sözü ayetin kendisi aktarır (51). İbn Abbas'a varan bir rivayet 51'den 54'ün 'büyük bir hükümranlık' sözüne kadar bu olay için indiğini söyler; zinciri tartışmalıdır. Sahih sayılan ikinci rivayet aynı sözü Ka'b b. Eşref'e verir ve 52'de bırakır. Olay ayette açık, kişisi ve yılı (624 ya da 627) kesin değil.")
de("BG-musa-0029", gerekce="Aynı ayet için üç ayrı olay anlatılır: Kureyş'in isteği (Mücâhid), Yahudilerin gökten kitap istemesi (İbn Abbas), bir Müslümanın kefaret sözü (Ebü'l-Âliye). Mücâhid'e kadar zincir sahihtir, ondan öteye kesiktir. Kureyş anlatısı Mekke'yi, sure ise Medine'yi gösterir.")
# Sahih olduğu sonradan görülen iki rivayet
de("BG-musa-0197", "s89", "946", olay_id="O-en-sevgili-is", baska_donemler="Hicretle Hudeybiye arasındaki her yıl.", sonuc="ayakta", guven="orta", yanlis_olur="Surenin parça parça indiği gösterilirse.", gerekce="Olayın tanığı Abdullah b. Selâm surenin bu söz üzerine indiğini ve baştan sona okunduğunu söyler; Hâkim, Zehebî ve İbn Hacer sahih sayar. 'Yapmayacağınızı niçin söylüyorsunuz?' (2) anlatıya uyar. Mûsâ ayeti surenin içinde olduğu için aynı olaya bağlanır, ama rivayet onu ayrıca anmaz. Yıl bilinmiyor.")
de("BG-musa-0178", "s90", baska_donemler="Hicretten sonraki her yıl; İbn Selâm'ın Müslüman oluşu ilk aylara da konur.", sonuc="ayakta", guven="dusuk", tarih_id="TR-046b-1", yanlis_olur="Ayetin surenin geri kalanıyla birlikte Mekke'de indiği bağımsız bir kanıtla gösterilirse.",
   gerekce="Olayın tanığı Avf b. Mâlik inişi açıkça söyler (sahih); Sa'd'ın sözü Buhârî ve Müslim'dedir. Taberî bu yüzden Abdullah görüşünü seçer. Karşısında ciddi bir görüş var: Mesrûk tanığın Mûsâ olduğunu söyler ve sure Mekkîdir. Bağ, yalnız 10. ayetin sonradan indiği kabul edilirse kurulur; güven bu yüzden düşük.")
# Âl-i İmrân 11: önceki taramada kaçan görüş
de("BG-musa-0045", karsi="880 s80 s81", guven="orta", gerekce="Benzetme ayettedir: 'Bunların tutumu Firavun ailesininki gibi.' Ardından 'İnkâr edenlere de ki: Yenileceksiniz' gelir (12). İnkârcıların Peygamber'in çağdaşları olduğunda görüş ayrılığı yok, ama rivayetlerin çoğu onların Medine Yahudileri olduğunu söyler; İbn Âşûr ile Mukātil müşrikleri anlar.")
de("BG-musa-0046", karsi="880")
# Derveze'nin ve yayın kolunun yeni tanıkları
for kimlik, t in (("BG-musa-0042", "882"), ("BG-musa-0047", "888"), ("BG-ibrahim-0021", "890"), ("BG-musa-0048", "896"), ("BG-musa-0049", "898"), ("BG-musa-0052", "917"), ("BG-musa-0053", "915"),
                  ("BG-musa-0054", "918"), ("BG-musa-0056", "920"), ("BG-musa-0057", "923"), ("BG-musa-0059", "924"), ("BG-ibrahim-0036", "926"), ("BG-musa-0084", "877"), ("BG-musa-0086", "879"),
                  ("BG-musa-0150", "905"), ("BG-ibrahim-0088", "907"), ("BG-musa-0152", "913"), ("BG-musa-0158", "871"), ("BG-musa-0193", "945"), ("BG-musa-0199", "945"), ("BG-musa-0201", "903"),
                  ("BG-musa-0202", "903"), ("BG-musa-0170", "y25"), ("BG-musa-0122", "y26")):
    de(kimlik, t)
de("BG-musa-0051", "902", "900", guven="orta", gerekce="Vâhidî İbn Abbas, Süddî ve Kelbî'ye bağlar, zincir vermez. Derveze de surenin akışından aynı sonuca varır: önceki ayetlerdeki Yahudilerin kınanması sürüyor.")
de("BG-musa-0151", karsi="909")
de("BG-ibrahim-0089", karsi="911")
de("BG-musa-0198", karsi="948")
de("BG-musa-0156", karsi="y22", gerekce="Yalnız İbn Âşûr söyler. Mûsâ kıssaları üzerine bir makale de bu ayetlerde iki elçiyi karşılaştıran yalnız Bikāî'yi bulduğunu yazar.")
de("BG-musa-0205", "937", guven="orta", gerekce="Sure eşlerle başlar (1-5), dört kadın örneğiyle biter (10-12). Zemahşerî ile Derveze bağı ayrı ayrı kurar. İbn Atıyye yorumu uzak bulur, çünkü ayet örneği inananlara verir; İbn Âşûr ikisinin çelişmediğini yazar.")
for x in rows:  # soy sayısı beşe çıktı
    g = x["gerekce"].replace("dört soyun üçü", "beş soyun dördü")
    if x["pasaj_id"][:3] == "033":
        g = g.replace("Dört soy da sureyi Hudeybiye'den önceye koyar", "Beş soyun dördü sureyi Hudeybiye'den önceye koyar, Muir biraz sonraya")
    x["gerekce"] = g.replace("Dört soy da", "Beş soy da").replace("dört soy da", "beş soy da")

RIVAYET = dict(dayanak="rivayet", ayirt_edici_oge="yok")
KONUSMA = dict(dayanak="rivayet", olay_id="O-yahudi-konusmalari", baska_donemler=YILSIZ)


def yeni(no, pasaj, duzey, kime, iddia, taniklar, sonuc, guven, gerekce, ayet="", **d):
    b = {**dict.fromkeys(s, ""), "bag_id": f"BG-musa-{no:04d}", "pasaj_id": pasaj + "-musa", "duzey": duzey, "muhatap": kime, "iddia": iddia, "sonuc": sonuc, "guven": guven, "gerekce": gerekce}
    b["ayet_bas"], b["ayet_son"] = (ayet.split("-") * 2)[:2] if ayet else ("", "")
    if sonuc == "ayakta" and duzey != "muhatap":
        b["on_kayit"] = GUN
    b.update(d)
    bag[b["bag_id"]] = b
    de(b["bag_id"], taniklar, d.get("karsi_taniklar", ""))
    b["karsi_taniklar"] = ";".join(x for x in b["karsi_taniklar"].split(";") if x.startswith("T-"))
    return b


YENI = [
    yeni(218, "003-011-011", "muhatap", "ehl-i-kitap", "Firavun ailesinin sonu, Bedir'deki yenilgiyi küçümseyen Medine Yahudilerine hatırlatılıyor.", "s78 s80 s81 880", "ayakta", "orta",
         "Taberî rivayetlere bakarak bunu seçer, İbn Atıyye rivayetlerin birbirini desteklediğini yazar, Derveze ayetlerin akışından aynı sonuca varır. İbn Âşûr müşrikleri anlar. Bu görüş ilk taramada kaçmıştı, çünkü rivayet 11. ayette değil 12. ayette durur.",
         dayanak="rivayet", karsi_taniklar="s82 s83", yanlis_olur="12-13. ayetlerdeki 'siz' sözünün müşriklere söylendiği daha güçlü kanıtla gösterilirse."),
    yeni(219, "003-011-011", "olay", "ehl-i-kitap", "Bölüm, Peygamber'in Bedir'den sonra Kaynukā çarşısında Yahudileri uyarması ve onların 'Bizimle savaşsaydın görürdün' demesi üzerine indi.", "s78 s79 s80", "ayakta", "orta",
         "İbn Abbas'a varan rivayetin zinciri tartışmalıdır: İbn Hacer bu haberi hasen, Elbânî zayıf sayar. Aynı haber iki ayrı yoldan daha gelir (Âsım b. Ömer, İkrime). 12-13. ayetler de 'Yenileceksiniz' der ve Bedir'i ibret gösterir. Rivayet 12-13 içindir; Firavun benzetmesi (11) hemen önünde, aynı sözün içindedir.",
         dayanak="rivayet", karsi_taniklar="s82", tarih_id="TR-003a-1", olay_id="O-kaynuka-uyari", baska_donemler="Bir anlatı aynı ayeti Uhud'dan sonraya koyar.", ayirt_edici_oge="'Yenileceksiniz' (12) ve 'Karşılaşan iki toplulukta sizin için bir ibret vardı' (13).",
         yanlis_olur="11. ayetin 12-13'ten ayrı bir zamanda indiği ya da rivayetin zayıf olduğu gösterilirse.", rakip_aciklama="Söz Bedir'de yenilen müşriklere söylenmiştir (İbn Âşûr, Mukātil)."),
    yeni(220, "004-047-047", "olay", "ehl-i-kitap", "Ayet, İbn Sûriyâ ile Ka'b b. Esed'in 'Getirdiğinin gerçek olduğunu bilmiyoruz' demesi üzerine indi.", "s84", "ayakta", "dusuk", "Ayet 'Ey kitap verilenler, indirdiğimize inanın' diye başlar, rivayetteki çağrıya uyar." + TARTISMALI,
         **KONUSMA, ayirt_edici_oge="'Ey kitap verilenler, yanınızdakini doğrulayan bu indirdiğimize inanın' (47).", karsi_taniklar="915", tarih_id="TR-004-9", yanlis_olur=CURUTEN, rakip_aciklama="Çağrı iki kişiye değil bütün topluluğadır; Derveze olayı kesin olarak belirleyemediğini yazar."),
    yeni(221, "005-066-068", "olay", "ehl-i-kitap", "68. ayet, bir grup Yahudinin 'Biz elimizdekini tutarız, sana inanmayız' demesi üzerine indi.", "s85", "ayakta", "dusuk", "Rivayetteki söz ayetin cevabına birebir uyar: 'Tevrat'ı uygulamadıkça tutunacak yeriniz yok.'" + TARTISMALI,
         ayet="68", **KONUSMA, ayirt_edici_oge="'Tevrat'ı ve İncil'i uygulamadıkça tutunacak yeriniz yok' (68).", tarih_id="TR-005-9", yanlis_olur=CURUTEN, rakip_aciklama="Ayet İncil'i de anar, bu yüzden Hristiyanlara da dönüktür."),
    yeni(222, "002-135-141", "olay", "ehl-i-kitap", "Ayet, Abdullah b. Sûriyâ'nın 'Doğru yol yalnız bizimkidir, bize uy' demesi üzerine indi.", "s88", "ayakta", "dusuk", "Söz ayette aktarılanla aynıdır: 'Yahudi ya da Hristiyan olun ki doğru yolu bulasınız' (135)." + TARTISMALI,
         ayet="135-136", **KONUSMA, ayirt_edici_oge="'Yahudi ya da Hristiyan olun ki doğru yolu bulasınız' (135).", tarih_id="TR-002-9", yanlis_olur=CURUTEN, rakip_aciklama="Ayet tek kişiye değil, bütün topluluğun çağrısına cevaptır."),
    yeni(223, "002-108-108", "olay", "ehl-i-kitap", "Ayet, iki Yahudinin 'Bize gökten bir kitap indir, ırmaklar akıt' demesi üzerine indi.", "s86", "gosterilemedi", "dusuk", "Zinciri tartışmalıdır. Aynı ayet için iki ayrı olay daha anlatılır ve ayet 'elçinize' der; bu söz müminlere daha uygundur (104. ayet 'Ey inananlar' diye başlar).",
         **RIVAYET, karsi_taniklar="746", tarih_id="TR-002-9", yanlis_olur="Öteki iki anlatının zayıf, bunun sağlam olduğu gösterilirse bağ yeniden kurulur.", rakip_aciklama="Ayet, Müslümanların çok soru sormasına karşı bir uyarıdır."),
    yeni(224, "002-108-108", "olay", "muminler", "Ayet, bir Müslümanın 'Keşke kefaretlerimiz İsrâiloğulları'nınki gibi olsa' demesi üzerine indi.", "s87", "gosterilemedi", "dusuk", "Muhataba en uygun anlatı budur, ama zinciri Ebü'l-Âliye'de kesilir: sahabiye ulaşmaz. Yılı da bilinmiyor.",
         **RIVAYET, karsi_taniklar="746", tarih_id="TR-002-9", yanlis_olur="Sahabiye ulaşan sağlam bir yol bulunursa bağ yeniden kurulur.", rakip_aciklama="Ayet tek bir soruya değil, soru sorma tutumuna karşıdır."),
    yeni(225, "020-009-098", "muhatap", "karsi-cikanlar", "Peygamber'e büyücü diyen Mekkelilere, Mûsâ'ya da aynı şeyi söyleyen Firavun'un kendi büyücülerinin bile inandığı anlatılıyor.", "y12", "ayakta", "dusuk", "Yalnız Ünsal'ın makalesinden okundu. Derveze aynı bağı A'râf'taki büyücüler için kurar (T-okuma-0638), Tâhâ'da ise yalnız inkârcılara genel bir ibret görür.",
         ayet="57-73", dayanak="mufessir", yanlis_olur="Kıssada büyücülük sözünün Mekkelilere dönük bir işaret taşımadığı gösterilirse."),
    yeni(226, "020-009-098", "donem", "muminler", "Mûsâ'nın kavmini gece yola çıkarması, Habeşistan'a göç eden Müslümanların korkusuna cevap veriyor.", "y9", "gosterilemedi", "dusuk", "Ünsal bunu bir ihtimal olarak yazar, kanıt göstermez. Surenin tarihi bütün Mekke dönemini kapsar.",
         ayet="77-79", dayanak="yorum", tarih_id="TR-020-9", kosul_id="KS-habes", baska_donemler="KS-iskence;KS-boykot", ayirt_edici_oge="yok", yanlis_olur="Tâhâ'nın göçten önce indiği gösterilirse.", rakip_aciklama="Denizden geçiş kıssanın kendi doruğudur."),
    yeni(227, "020-009-098", "olay", "peygamber", "Buzağıya tapma sahnesi, Habeşistan'da din değiştiren Ubeydullah b. Cahş yüzünden üzülen Peygamber'i avutuyor.", "y10", "gosterilemedi", "dusuk", "Ünsal'ın yorumudur, rivayeti yok. Surenin göç sırasında indiğini varsayar; din değiştirme ondan sonradır, yani bağ geriye dönük bir okumadır.",
         ayet="83-98", dayanak="yorum", tarih_id="TR-020-9", ayirt_edici_oge="yok", yanlis_olur="Surenin din değiştirmeden sonra indiği gösterilirse bağ yeniden kurulur.", rakip_aciklama="Buzağı sahnesi kıssanın kendi parçasıdır."),
]
kimlikler = {x["bag_id"] for x in YENI}
rows = [x for x in rows if x["bag_id"] not in kimlikler]
son = max(i for i, x in enumerate(rows) if x["bag_id"].startswith("BG-musa-"))
rows[son + 1:son + 1] = YENI
yaz("baglar.sistem.csv", s, rows)
print(len(rows), "bağ")
