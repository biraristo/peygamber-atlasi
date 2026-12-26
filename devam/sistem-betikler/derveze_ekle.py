"""Mûsâ ve İbrâhim bağlarına Derveze tefsirinin tanıklarını ve sonradan bulunan düzeltmeleri işler.

Tekrar çalıştırılabilir: var olan tanığı ikinci kez yazmaz. Kullanım: python3 derveze_ekle.py <veri klasörü>
"""
import csv, os, sys
YOL = os.path.join(sys.argv[1], "baglar.sistem.csv")
with open(YOL, encoding="utf-8", newline="") as f:
    satirlar = list(csv.DictReader(f)); basliklar = list(satirlar[0])
bag = {r["bag_id"]: r for r in satirlar}


def ekle(kimlik, tanik="", karsi="", **degisen):
    for alan, yeni in (("taniklar", tanik), ("karsi_taniklar", karsi)):
        eski = [x for x in bag[kimlik][alan].split(";") if x]
        for n in yeni.split():
            t = n if n.startswith("T-") else f"T-okuma-{int(n):04}"
            if t not in eski:
                eski.append(t)
        bag[kimlik][alan] = ";".join(eski)
    bag[kimlik].update(degisen)


# Karşı görüşler
KARSI_ALA = "Mesajın eskiliği ayette açık. Sözün müşriklere dönük olduğunu İbn Âşûr ile Bikāî söyler. Derveze 16. ayetteki sözün belli bir topluluğa değil, bütün insanlara söylendiğini yazar; bu yüzden güven orta düzeyde kalır."
ekle("BG-musa-0003", "558", "562", gerekce=KARSI_ALA)
ekle("BG-ibrahim-0107", "559", "563", gerekce=KARSI_ALA)
KARSI_NECM = "Aynı ayetler için beş ayrı kişi anılır. Rivayetlerin hepsi 'hakkında indi' kalıbındadır, sağlamlık hükmü bulunamadı ve olayın yılı bilinmiyor. Derveze de bu rivayetlerin ayetin metnine uymadığını yazar."
ekle("BG-musa-0005", "", "626", gerekce=KARSI_NECM)
ekle("BG-ibrahim-0102", "", "627", gerekce=KARSI_NECM)
ekle("BG-musa-0029", "", "746", gerekce="Beş ayrı anlatı var. Kureyş anlatıları Mekke'yi, sure ise Medine'yi gösterir. Hiçbirinin sağlamlık hükmü bulunamadı; Derveze hiçbirinin sahih hadis kitaplarında geçmediğini yazar.")
ekle("BG-musa-0080", "", "862 863")
ekle("BG-musa-0133", "824", "822")
ekle("BG-musa-0145", "836", "837", gerekce="Kelbî'nin zincirsiz sözüdür. Aynı yolculuk 26:197 ve Kehf için de anlatılır, üçü de yıl vermez. Derveze de ayetlerin doğrudan bu olay yüzünden inmediğini söyler.")
# Aynı şeyi ayrıca söyleyen Derveze sözleri
for kimlik, tanik in (("BG-musa-0008", "638"), ("BG-musa-0011", "643"), ("BG-musa-0014", "733"), ("BG-musa-0021", "740"), ("BG-musa-0028", "745 747"),
                      ("BG-musa-0038", "769"), ("BG-musa-0078", "860"), ("BG-musa-0079", "861"), ("BG-musa-0090", "848 851"), ("BG-musa-0091", "848"),
                      ("BG-musa-0096", "857"), ("BG-musa-0097", "859"), ("BG-musa-0107", "844"), ("BG-musa-0113", "792"), ("BG-musa-0115", "804"),
                      ("BG-musa-0127", "677"), ("BG-musa-0129", "817 819"), ("BG-musa-0135", "826"), ("BG-musa-0138", "831"), ("BG-musa-0139", "831"),
                      ("BG-musa-0140", "832"), ("BG-musa-0146", "839"), ("BG-musa-0186", "589"), ("BG-musa-0212", "582"),
                      ("BG-ibrahim-0064", "793"), ("BG-ibrahim-0065", "797"), ("BG-ibrahim-0076", "719"), ("BG-ibrahim-0101", "629")):
    ekle(kimlik, tanik)
# Güveni değişen bağlar
ekle("BG-musa-0211", "582", guven="orta", gerekce="Şinkītî bu iki ayet için, Derveze surenin bütünü için ayrı ayrı söyler; 10. ayet inananlara eziyet edenleri anar.")
ekle("BG-musa-0047", "9 T-sistem-0072", guven="orta", gerekce="İbn Âşûr, Ebüssuûd ve Bikāî ayrı ayrı söyler. Ayet 'De ki: … inandık' diye bir cevaptır, ama kime verildiği yazılı değil.")
# Tek kaynağa dayanmayı sürdürenler: Derveze yakın bir şey söyler, aynı şeyi söylemez
ekle("BG-musa-0009", "", "", gerekce="Yalnız İbn Âşûr açıkça söyler. Derveze kıssanın inananlara teselli verdiğini yazar (T-okuma-0638), ama yurt sahibi olmaktan söz etmez. Bikāî ile Muhammed Şefî Peygamber'e teselliden söz eder, bu ayrı bir iddiadır.")
ekle("BG-musa-0116", "", "", gerekce="Yalnız Bikāî söyler. Derveze kıssanın inananlara da örnek olduğunu yazar (T-okuma-0806), ama büyücülerin direnişine bağlamaz.")
# İbrâhim turunda bulunan, Mûsâ'da eksik kalan iddia
if "BG-musa-0217" not in bag:
    yeni = dict(bag["BG-ibrahim-0037"], bag_id="BG-musa-0217", pasaj_id="004-163-165-musa")
    son = max(i for i, r in enumerate(satirlar) if r["bag_id"].startswith("BG-musa-"))
    satirlar.insert(son + 1, yeni)
with open(YOL, "w", encoding="utf-8", newline="") as f:
    y = csv.DictWriter(f, basliklar, lineterminator="\n"); y.writeheader(); y.writerows(satirlar)
print(len(satirlar), "bağ")
