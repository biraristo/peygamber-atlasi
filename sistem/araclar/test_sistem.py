"""Denetim ve sınama kurallarının gerçekten çalıştığını gösterir.

Çalıştırma: python3 -m unittest discover -s araclar   (sistem klasöründe)
"""
import contextlib
import csv
import io
import random
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sina  # noqa: E402
import sistem  # noqa: E402

sina.KARISTIRMA = 500  # testlerin hızı için; gerçek sınamada 5000

TABAN = {
    "sureler": [dict(sure_no=n, ad=f"Sure {n}", ayet_sayisi=100) for n in range(1, 115)],
    "peygamberler": [dict(peygamber="musa", ad="Musa", kume="yirmi-bes"), dict(peygamber="nuh", ad="Nuh", kume="yirmi-bes")],
    "kaynaklar": [dict(kaynak_id=k, ad=k, yazar=k, dil="ar", tur="tefsir", erisim="tam-metin", okuma="ilgili-bolumler", telif="kamu-mali")
                  for k in ("taberi", "suyuti", "sevkani", "razi")],
    "kaynak_baglari": [dict(alan_id="sevkani", veren_id="suyuti", derece="metin-aktarimi", dayanak="ölçüm", guven="yuksek")],
    "nuzul_birimleri": [dict(birim_id="B-020", sure_no=20, ayet_bas=1, ayet_son=100, bolunme="butun-sure")],
    "pasajlar": [dict(pasaj_id="020-009-098-musa", sure_no=20, ayet_bas=9, ayet_son=98, peygamber="musa", anilis="ad",
                      hacim="uzun-kissa", sahne="Ateş", birim_id="B-020", sinir_guveni="yuksek")],
    "rivayetler": [dict(rivayet_id="R-x-0001", ozet="ö", ilk_soyleyen="İbn Abbas", tabaka="tanik-olmayan-sahabi", isnad="kesintisiz",
                        sihhat="sahih", hukmu_veren="Buhârî", kalip="olay-uzerine-indi", siyak_uyumu="uyumlu", tarih_celiskisi="yok")],
    "taniklar": [dict(tanik_id="T-x-0002", pasaj_id="020-009-098-musa", katman="bag", kaynak_id="razi", yer="20:9", asil_metin="m",
                      turkce="t", soz_kimin="yazarin-kendi-sozu", kok="kendi", yon="destekler", okuma="bolum-okundu"),
                 dict(tanik_id="T-x-0001", pasaj_id="020-009-098-musa", katman="bag", kaynak_id="taberi", yer="20:9", asil_metin="m",
                      turkce="t", soz_kimin="yazarin-kendi-sozu", kok="kendi", yon="destekler", okuma="bolum-okundu")],
    "siyer_olaylari": [dict(olay_id="O-hicret", ad="Hicret", en_erken=622, en_gec=622, anlatim="a", tarih_dayanagi="kuran-disi",
                            kaynaklar="taberi", guven="yuksek")],
    "kosullar": [dict(kosul_id="KS-boykot", ad="Boykot", taraf="muminler", en_erken=616, en_gec=620, ayirt_edici="Açlık",
                      yalniz_kurandan="hayir", kaynaklar="taberi")],
    "tarihler": [dict(tarih_id="TR-020-1", birim_id="B-020", durum="esas", en_erken=610, en_gec=617, dayanak_turu="okunma-rivayeti",
                      kissa_icerigi_kullanildi="hayir", guven="orta", gerekce="g", kilit_tarihi="2026-12-26")],
    "baglar": [dict(bag_id="BG-x-0001", pasaj_id="020-009-098-musa", duzey="donem", muhatap="peygamber", iddia="i", dayanak="mufessir",
                    taniklar="T-x-0001;T-x-0002", tarih_id="TR-020-1", kosul_id="KS-boykot", baska_donemler="yok", ayirt_edici_oge="öge",
                    yanlis_olur="y", rakip_aciklama="r", on_kayit="2026-12-27", sonuc="ayakta", guven="orta", gerekce="g")],
    "onceki_eserler": [dict(eser="cikis", ad="Çıkış", tur="tevrat", gelenek="yahudi", dil="İbranice", tarih="MÖ 6.-5. yüzyıl", yil_bas=-600,
                            yil_son=-400, kuran_oncesi="evet")],
    "onceki_metinler": [dict(metin_id="CC-0226", eser="cikis", yer="3:1-6", okuma="yayindaki-ceviri", adres="https://ornek")],
    "arka_planlar": [dict(arka_plan_id="musa-ates", peygamberler="musa", konu="Ateş", tur="ortak-hikaye", onceki="ö", kuran="k", ortak="o",
                          fark="f", guven="yuksek")],
    "arka_plan_ayetleri": [dict(arka_plan_id="musa-ates", sure_no=20, ayet_bas=9, ayet_son=16)],
    "arka_plan_metinleri": [dict(arka_plan_id="musa-ates", sira=1, metin_id="CC-0226", ne="Yanan çalı")],
}


def veri_kur(**degisen):
    """Taban veriyi, verilen tabloları değiştirerek geçici klasöre yazar ve yükler."""
    tablolar = {**TABAN, **degisen}
    gecici = tempfile.TemporaryDirectory()
    unittest.addModuleCleanup(gecici.cleanup)
    klasor = Path(gecici.name)
    for ad, satirlar in tablolar.items():
        with (klasor / f"{ad}.test.csv").open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, [s["ad"] for s in sistem.TABLOLAR[ad]["sutunlar"]])
            w.writeheader()
            w.writerows(satirlar)
    return sistem.Veri(klasor)


def degistir(tablo, **alanlar):
    return {tablo: [{**TABAN[tablo][0], **alanlar}] + TABAN[tablo][1:]}


class Denetim(unittest.TestCase):
    def hatalar(self, veri):
        return [i for tur, _, i in sistem.denetle(veri) if tur == "hata"]

    def beklenir(self, parca, **degisen):
        hatalar = self.hatalar(veri_kur(**degisen))
        self.assertTrue(any(parca in h for h in hatalar), f"'{parca}' beklenirken: {hatalar}")

    def test_dogru_veri_hatasiz(self):
        self.assertEqual(self.hatalar(veri_kur()), [])

    def test_bicim_ve_baglanti(self):
        self.beklenir("peygamberler tablosunda yok", **degistir("pasajlar", peygamber="hayali", pasaj_id="020-009-098-hayali"))
        self.beklenir("pasaj_id ile sütunlar farklı", **degistir("pasajlar", ayet_bas=10))
        self.beklenir("suresi 100 ayet", **degistir("pasajlar", ayet_son=200, pasaj_id="020-009-200-musa"))
        self.beklenir("şunlardan biri olmalı", **degistir("pasajlar", hacim="kocaman"))
        self.beklenir("iki kez var", pasajlar=TABAN["pasajlar"] * 2)

    def test_arka_plan(self):
        self.beklenir("Kur'an'dan önce gösterilemez", **degistir("onceki_eserler", yil_bas=700, yil_son=800))
        self.beklenir("yıl aralığı ters", **degistir("onceki_eserler", yil_bas=-400, yil_son=-600))
        self.beklenir("açılmayan metnin açıklaması boş", **degistir("onceki_metinler", okuma="acilmadi"))
        self.beklenir("onceki_eserler tablosunda yok", **degistir("onceki_metinler", eser="hayali"))
        self.beklenir("kaydın ayeti yok", arka_plan_ayetleri=[])
        self.beklenir("suresi 100 ayet", **degistir("arka_plan_ayetleri", ayet_son=101))
        uyarilar = [i for tur, _, i in sistem.denetle(veri_kur(**degistir("onceki_eserler", kuran_oncesi="tartismali"))) if tur == "uyari"]
        self.assertTrue(any("itiraz yazılmalı" in u for u in uyarilar), uyarilar)

    def test_dongu_engellenir(self):
        self.beklenir("döngü: tarih kıssanın içeriğinden", **degistir("tarihler", kissa_icerigi_kullanildi="evet", guven="dusuk"))
        self.beklenir("döngü: bu koşul yalnız Kur'an'dan", **degistir("kosullar", yalniz_kurandan="evet"))
        self.beklenir("tarih kilitlenmeden", **degistir("tarihler", kilit_tarihi=""))
        self.beklenir("kilitlenmeden önce yazılmış", **degistir("baglar", on_kayit="2026-12-20"))

    def test_guven_tavani(self):
        self.beklenir("bağ güveni en çok 'orta'", **degistir("baglar", guven="yuksek"))
        self.beklenir("bağ güveni en çok 'dusuk'", **degistir("baglar", dayanak="yorum"))
        self.beklenir("tarih güveni en çok 'orta'", **degistir("tarihler", guven="yuksek"))
        self.beklenir("tarih güveni en çok 'dusuk'", **degistir("tarihler", dayanak_turu="icerik"))
        self.beklenir("bağ henüz sınanmadı", **degistir("baglar", sonuc="sinanmadi"))

    def test_bag_tarih_guvenini_asamaz(self):
        self.beklenir("tarih güveni", **degistir("tarihler", guven="dusuk"))

    def test_ayirt_edici_oge_yoksa_donem_bagi_yok(self):
        self.beklenir("ayırt edici öge yoksa", **degistir("baglar", ayirt_edici_oge="yok"))
        self.beklenir("'yanlis_olur' boş", **degistir("baglar", yanlis_olur=""))

    def test_donem_tarihle_kesismeli(self):
        self.beklenir("kesişmiyor", **degistir("kosullar", en_erken=623, en_gec=625))

    def test_mufessir_bagi_iki_kume_ister(self):
        self.beklenir("tek bağımsız küme", **degistir("baglar", taniklar="T-x-0001"))

    def test_curuyen_bag_saklanir(self):
        veri = veri_kur(**degistir("baglar", sonuc="curudu", guven="dusuk", kosul_id="", ayirt_edici_oge="yok"))
        self.assertEqual(self.hatalar(veri), [])

    def test_donem_resmi(self):
        satir = dict(pasaj_id="020-009-098-musa", kosul_id="KS-boykot", iliski="bagli", ne_oluyordu="n", aleyhte="a")
        self.assertEqual(self.hatalar(veri_kur(donem_resmi=[satir])), [])
        self.beklenir("yalnız biri dolu", donem_resmi=[{**satir, "olay_id": "O-hicret"}])
        self.beklenir("aynı sonuçla bir bağ yok", donem_resmi=[{**satir, "iliski": "curudu"}])
        hicret = {**satir, "kosul_id": "", "olay_id": "O-hicret"}
        self.beklenir("kesişmiyor", donem_resmi=[{**hicret, "iliski": "arka-plan"}])
        self.beklenir("tanık gerekir", donem_resmi=[{**hicret, "iliski": "sonraki-kullanim"}])

    def test_bag_araligi_pasaj_icinde(self):
        self.beklenir("pasajın dışında", **degistir("baglar", ayet_bas=5, ayet_son=20))

    def test_okunma_rivayeti_alt_sinir_vermez(self):
        self.beklenir("alt sınır vermez", **degistir("tarihler", en_erken=613, dayanak_turu="okunma-rivayeti"))

    def test_kelime_aramasi_kanit_degil(self):
        self.beklenir("yalnız kelime aramasıyla", **degistir("taniklar", okuma="yalniz-kelime"))

    def test_rivayet_koku(self):
        self.beklenir("rivayetin kökü bir rivayet_id", **degistir("taniklar", soz_kimin="rivayet"))
        self.beklenir("hükmü veren yok", **degistir("rivayetler", hukmu_veren=""))

    def test_uzlasi_iki_soy_ister(self):
        self.beklenir("en az iki ayrı soy", **degistir("tarihler", dayanak_turu="siralama-uzlasisi"))


class BagimsizTanik(unittest.TestCase):
    def tanik(self, no, kaynak, kok="kendi", kimin="yazarin-kendi-sozu"):
        return {**TABAN["taniklar"][0], "tanik_id": f"T-x-{no:04}", "kaynak_id": kaynak, "kok": kok, "soz_kimin": kimin}

    def kume_sayisi(self, *taniklar):
        veri = veri_kur(taniklar=list(taniklar))
        return len(sistem.bagimsiz_kumeler(veri, [t["tanik_id"] for t in taniklar]))

    def test_ayni_rivayet_tek_kume(self):
        self.assertEqual(self.kume_sayisi(self.tanik(1, "taberi", "R-x-0001", "rivayet"), self.tanik(2, "razi", "R-x-0001", "rivayet")), 1)

    def test_aktaran_eser_ayri_sayilmaz(self):
        self.assertEqual(self.kume_sayisi(self.tanik(1, "suyuti"), self.tanik(2, "sevkani")), 1)

    def test_bagsiz_eserler_ayri_sayilir(self):
        self.assertEqual(self.kume_sayisi(self.tanik(1, "taberi"), self.tanik(2, "razi")), 2)

    def test_ayni_derlemedeki_iki_rivayet_ayri_kok(self):
        ikinci = {**TABAN["rivayetler"][0], "rivayet_id": "R-x-0002"}
        taniklar = [self.tanik(1, "suyuti", "R-x-0001", "rivayet"), self.tanik(2, "suyuti", "R-x-0002", "rivayet")]
        veri = veri_kur(taniklar=taniklar, rivayetler=TABAN["rivayetler"] + [ikinci])
        self.assertEqual(len(sistem.bagimsiz_kumeler(veri, ["T-x-0001", "T-x-0002"])), 2)

    def test_kok_zinciri_ve_dongu(self):
        self.assertEqual(self.kume_sayisi(self.tanik(1, "taberi"), self.tanik(2, "razi", "T-x-0001", "adiyla-aktarim")), 1)
        veri = veri_kur(taniklar=[self.tanik(1, "taberi", "T-x-0002", "adiyla-aktarim"), self.tanik(2, "razi", "T-x-0001", "adiyla-aktarim")])
        self.assertTrue(sistem.kok_bul(veri)[1])


class Sinama(unittest.TestCase):
    """Bilinen sonuçlu yapay veride sınamalar doğru karar veriyor mu."""

    def sirali_veri(self, pay, kontrol_pay=None):
        siralamalar, degerler = [], []
        for ad, soy in (("a1", "a"), ("a2", "a"), ("b1", "b"), ("c1", "c")):
            siralamalar.append(dict(siralama_id=ad, ad=ad, sahibi=ad, tur="nuzul-rivayet", birim="sure", soy=soy, soy_gerekcesi="g",
                                    kissa_icerigi_kullaniyor="hayir", asil_kaynak_id="taberi", asil_mi="asil"))
            kaydir = {"a": 0, "b": 3, "c": -3}[soy]
            degerler += [dict(siralama_id=ad, sure_no=n, sira=n + (kaydir if n % 2 else 0)) for n in range(1, 115)]
        pasajlar, motifler = [], []
        for peygamber, p in (("musa", pay), ("nuh", kontrol_pay)):
            for n in range(5, 111, 5):
                kimlik = f"{n:03}-001-010-{peygamber}"
                pasajlar.append({**TABAN["pasajlar"][0], "pasaj_id": kimlik, "sure_no": n, "ayet_bas": 1, "ayet_son": 10, "peygamber": peygamber, "birim_id": ""})
                sayi = round(10 * p(n)) if p else 0
                motifler += [dict(pasaj_id=kimlik, ayet=a, motif_id="kavim" if a <= sayi else "hasim", kodlayan="tur-1") for a in range(1, 11)]
        return veri_kur(siralamalar=siralamalar, sira_degerleri=degerler, pasajlar=pasajlar, ayet_motifleri=motifler, taniklar=[], tarihler=[], baglar=[],
                        motifler=[dict(motif_id="kavim", ad="k", eksen="elci-kavmi", tanim="t"), dict(motif_id="hasim", ad="h", eksen="elci-hasim", tanim="t")])

    def calistir(self, komut, veri, *arg):
        cikti = io.StringIO()
        with contextlib.redirect_stdout(cikti):
            komut(veri, list(arg), False)
        return cikti.getvalue()

    def test_gercek_kayma_bulunur(self):
        self.assertIn("öteki peygamberlerden ayrılıyor (3/3", self.calistir(sina.komut_kayma, self.sirali_veri(lambda n: n / 114, lambda n: (n % 3) / 3), "musa", "elci-kavmi"))

    def test_rastgele_dagilim_kayma_sayilmaz(self):
        rnd = random.Random(1)
        self.assertIn("gösterilemedi", self.calistir(sina.komut_kayma, self.sirali_veri(lambda n: rnd.random()), "musa", "elci-kavmi"))

    def test_genel_kayma_peygambere_ozgu_sayilmaz(self):
        self.assertIn("özgü olduğu gösterilemedi", self.calistir(sina.komut_kayma, self.sirali_veri(lambda n: n / 114, lambda n: n / 114), "musa", "elci-kavmi"))

    def test_yalniz_metin_soylarina_dayanan_kayma_tartismalidir(self):
        veri = self.sirali_veri(lambda n: n / 114)
        for x in veri["siralamalar"]:
            x["tur"] = "nuzul-rivayet" if x["soy"] == "a" else "uslup-olcumu"
        yeni = {n: n if n % 5 else (n * 37) % 115 + n / 4 for n in range(1, 115)}  # ölçülen surelerde dağınık, yön aynı
        for x in veri["sira_degerleri"]:
            if x["siralama_id"] in ("a1", "a2"):
                x["sira"] = str(yeni[int(x["sure_no"])])
        self.assertIn("tartışmalı", self.calistir(sina.komut_kayma, veri, "musa", "elci-kavmi"))

    def test_soy_tek_oy(self):
        veri = self.sirali_veri(lambda n: 0)
        self.assertEqual(set(sina.Sirala(veri).soy_konumlari(20)), {"a", "b", "c"})
        self.assertIn("aynı yönde", self.calistir(sina.komut_once, veri, "10", "100"))

    def test_icerikli_liste_oy_kullanmaz(self):
        veri = self.sirali_veri(lambda n: 0)
        veri["siralamalar"][3]["kissa_icerigi_kullaniyor"] = "evet"
        self.assertNotIn("c", sina.Sirala(veri).soy_konumlari(20))
        self.assertIn("c", sina.Sirala(veri, icerikli=True).soy_konumlari(20))

    def test_kismi_liste_olcege_oturur(self):
        veri = self.sirali_veri(lambda n: 0)
        veri["siralamalar"].append({**veri["siralamalar"][0], "siralama_id": "a3"})
        veri["sira_degerleri"].extend({**veri["sira_degerleri"][0], "siralama_id": "a3", "sure_no": str(n), "sira": str(n)} for n in range(1, 31))
        self.assertLess(sina.Sirala(veri).konum("a3", 30), 0.3)  # 30 surelik listenin sonu, 114'ün sonu değildir

    def test_parcali_liste_siralamayi_korur(self):
        veri = self.sirali_veri(lambda n: 0)
        satirlar = [x for x in veri["sira_degerleri"] if x["siralama_id"] == "c1" and x["sure_no"] == "50"]
        satirlar[0].update(ayet_bas="1", ayet_son="10")
        veri["sira_degerleri"].append({**satirlar[0], "ayet_bas": "11", "ayet_son": "20", "sira": "100"})
        s = sina.Sirala(veri)
        self.assertLess(s.konum("c1", 50, 1, 10), s.konum("c1", 50, 11, 20))

    def test_katman_sirasi(self):
        cikti = self.calistir(sina.komut_katman, self.sirali_veri(lambda n: 0), "musa")
        self.assertLess(cikti.index("005-001-010-musa"), cikti.index("110-001-010-musa"))

    def test_tau(self):
        self.assertAlmostEqual(sina.tau([1, 2, 3, 4], [1, 2, 3, 4]), 1)
        self.assertAlmostEqual(sina.tau([1, 2, 3, 4], [4, 3, 2, 1]), -1)

    def test_aralik_yayilimi(self):
        veri = self.sirali_veri(lambda n: 0)
        veri.tablolar["nuzul_birimleri"] = [dict(birim_id=f"B-{n:03}", sure_no=str(n), ayet_bas="1", ayet_son="100", bolunme="butun-sure", _yer="") for n in (10, 50, 90)]
        veri.tablolar["tarihler"] = [{**{k: str(v) for k, v in TABAN["tarihler"][0].items()}, "birim_id": "B-050", "en_erken": "615", "en_gec": "616"}]
        cikti = self.calistir(sina.komut_aralik, veri)
        self.assertIn("B-010,610,616,-,B-050", cikti)
        self.assertIn("B-090,610,632.5,-,-", cikti)  # okunma rivayeti alt sınır vermez
        veri["nuzul_birimleri"][1]["bolunme"] = "kesit"  # birkaç ayetin tarihi bütün surelere yayılmaz
        with self.assertRaises(SystemExit):
            self.calistir(sina.komut_aralik, veri)

    def test_aralikta_esit_sira_cekimserdir(self):
        def ust_sinir(esit_soylar):
            veri = self.sirali_veri(lambda n: 0)
            veri.tablolar["nuzul_birimleri"] = [dict(birim_id=f"B-{n:03}", sure_no=str(n), ayet_bas="1", ayet_son="100", bolunme="butun-sure", _yer="") for n in (10, 50)]
            veri.tablolar["tarihler"] = [{**{k: str(v) for k, v in TABAN["tarihler"][0].items()}, "birim_id": "B-050", "en_erken": "615", "en_gec": "616"}]
            asil = sina.Sirala.soy_konumlari
            with mock.patch.object(sina.Sirala, "soy_konumlari", lambda s, *k: {x: 0.5 if x in esit_soylar else y for x, y in asil(s, *k).items()}):
                return self.calistir(sina.komut_aralik, veri)
        self.assertIn("B-010,610,616,-,B-050", ust_sinir("c"))      # iki soy ayırıyor, biri çekimser
        self.assertIn("B-010,610,632.5,-,-", ust_sinir("bc"))       # tek soy yetmez


if __name__ == "__main__":
    unittest.main()
