# Olay #010 — Cürhüm'ün Mekke'den Çıkarılması ve Zemzem'in Kapatılması (`O-010-curhum`)

CÜMLE: Kâbe yöneticisi Cürhüm kabilesinin zulüm sebebiyle Mekke'den çıkarılması, Zemzem'in kapatılması, Kâbe eşyalarının gömülmesi ve Huzâa yönetimine geçişi.
SİTE KİMLİĞİ: curhum
DENETİM: bekleniyor

> **Dosya Durumu:** 12 Modüllü Düzeltilmiş Tam Monografi (`KURALLAR-v3.md` ve `SABLON.md` v2.1 Uyumlu) · **Hazırlayan:** Kalfa Gemini · **Yapılandırılmış Tanıklar:** `T-010-curhum-01` .. `T-010-curhum-30` (`olaylar/010-curhum/taniklar.jsonl`) · **Not:** Klasik eser cilt ve sayfa numaraları OpenITI açık metinlerindeki sayfa sonu işaretlerine (`PageVxxPyyy`) göredir.

---

## Modül I — Kimlik, Tarihleme Analizi ve Takvim Çevirisi

### 1.1. Olay Kimlik Kartı

| Alan | Değer |
|---|---|
| **`olay_id`** | `O-010-curhum` *(ilk teslimdeki dayanaksız `O-200-350-curhum` bandı kaldırıldı)* |
| **`donem_id`** | `D0-eski-arka-plan` (610 Öncesi Arka Plan / Mekke ve Kâbe Yönetiminin Devri) |
| **`SİTE KİMLİĞİ`** | `curhum` *(kaynak: `depo-okuma/devam/isler/olaylar.md`, 4. satır)* |
| **Olay Başlığı** | Cürhüm'ün Mekke'den Çıkarılması, Zemzem'in Kapatılması ve Huzâa'ya Geçiş |
| **Önem Derecesi** | `ana` |
| **Tarih** | **Bilinmiyor.** Çağdaş yazıt, sikke veya dış kronik yoktur. Klasik kaynaklar olayı yalnızca "Hz. Peygamber'in doğumundan yüzyıllar önce" çerçevesine yerleştirir ve Huzâa yönetimi için yıl türü belirtilmemiş yuvarlak süreler (300 veya 500 yıl) aktarır [T-010-curhum-05, T-010-curhum-12, T-010-curhum-26]. |
| **Tarih ve Olay Güven Derecesi** | Tarih: `bilinmiyor` / `düşük`; olayın çekirdeği ve ayrıntıları: `düşük` (tüm anlatılar olaydan yüzyıllar sonra yazıya geçmiş siyer ve tarih rivayetleridir; çıkaran güç, gömüyü yapan kişi, gömülen eşya ve sürgün yönü konusunda kendi aralarında belirgin biçimde ayrılırlar [T-010-curhum-07, T-010-curhum-09, T-010-curhum-12, T-010-curhum-13, T-010-curhum-15]). |
| **Merkez Konum & Doğrulanmış Modern Referans** | Mekke — Kâbe (`21.4225° K, 39.826167° D`) ve Zemzem kuyusu (`21.422568° K, 39.826524° D`) [T-010-curhum-29, T-010-curhum-30]. Anlatılarda geçen diğer Mekke içi ve dışı yer adları (Kuaykıân, Ecyâd, Fâdıh, el-Matâbih, el-Hacûn, es-Safâ, Ebû Kubeys, Kedâ, Batn-ı Merr, Yemen, Kanvenâ, Haly, Cüheyne toprağı / İdam) için bu dosyada modern koordinat ve mesafe ölçümü yapılmamıştır [T-010-curhum-04, T-010-curhum-07, T-010-curhum-12, T-010-curhum-15]. |

### 1.2. Tarihleme Analizi ve Belirsizlik Sınırları

Cürhüm kabilesinin Mekke'den çıkarılmasına kesin veya daraltılmış bir miladî yıl aralığı verilemez. İlk teslimde kullanılan `~MS 200–350` bandı kaynakların sunduğu verilerden çıkmamaktadır; bu nedenle `009-putlarmekke` denetim kararıyla aynı ilke benimsenerek olayın tarihi **bilinmiyor** bırakılmıştır:

1. **Klasik Süre Rivayetlerinin Çelişkisi ve Yıl Türü Belirsizliği:**
   - İbn Hacer (*Fethu'l-bârî* 6/548), İbnü'l-Kelbî'den aktararak Cürhüm'ün sürülmesinin ardından Huzâa'nın Kâbe yönetimini son yönetici Ebû Gubşân el-Muhteriş b. Huleyl'e kadar **300 yıl** elinde tuttuğunu kaydeder [T-010-curhum-05].
   - Buna karşılık Ezrakî (*Ahbâru Mekke* 1/100), Amr b. Luhay ve oğullarının Kâbe yönetimini Huleyl b. Hubeşiyye'ye kadar **500 yıl** sürdürdüğünü yazar [T-010-curhum-12]. Ertürk (2022, s. 232) de klasik kaynaklardaki bu üç yüzyıl ve beş yüzyıl rivayetlerini (İbn Kesîr 3/186 atfıyla) yan yana aktarır [T-010-curhum-26].
   - Ne Kusay b. Kilâb'ın Kâbe yönetimini devralışı için çağdaş belgelere dayanan kesin bir miladî yıl vardır ne de 300 ve 500 gibi yuvarlak sayıların güneş yılı mı yoksa kamerî (ay) yılı mı olduğu metinlerde belirtilir [T-010-curhum-05, T-010-curhum-12].
2. **Koşullu Aritmetik Örneklerin Gösterdiği Sınır:**
   - Geleneksel yaklaşımla Kusay'ın yönetim devri varsayımsal olarak MS 440–480 kabul edilse bile, bundan 300 güneş yılı çıkarıldığında sonuç **140–180** verir (`140–200` veya `200–350` değil); 300 kamerî yıl çıkarıldığında (yak. 291 güneş yılı) sonuç **149–189** olur. Aynı varsayımdan 500 yıl çıkarıldığında ise MÖ 1. yüzyıl sonu ile MS 1. yüzyıl başlarına düşülür.
   - Bu hesaplamalar tarihleme kanıtı değil, klasik rivayetlerdeki yuvarlak sürelerden `200–350` gibi bir miladî bandın üretilemeyeceğini gösteren koşullu aritmetik örneklerdir. Üstelik 350 yılı 3. yüzyılda değil 4. yüzyıldadır.
3. **Ertürk (2022) Kaydının Gerçek Bağlamı:**
   - Ertürk (2022, s. 231) Amr b. Luhay'ın doğum ve ölüm tarihlerinin **bilinmediğini** açıkça yazar [T-010-curhum-26]. Ertürk'ün s. 232'de andığı *"yaklaşık M. V. ya da M. III. yüzyıl"* ifadesi Cürhüm'ün çıkarılış tarihi değil, Me'rib Seddi'nin yıkılış dönemlerinde Ezd topluluğunun Yemen'den kuzeye ayrılması bağlamındaki genel göç tahminidir [T-010-curhum-26]. Dolayısıyla kısa nesep hesabından veya bu makaleden `200–350` aralığı çıkarılamaz.
4. **Putların Mekke'ye Getirilişiyle (`009-putlarmekke`) Aynı Yıla Sabitlenemez:**
   - Klasik kaynaklar Cürhüm'ün çıkarılışı ile Amr b. Luhay'ın iktidarı ve putları getirmesi arasında tek bir eşzamanlılık kurmaz. *Kitâbü'l-Esnâm* (1/8) ve *Târîhu't-Taberî* (2/284) Cürhüm'ü çıkaran önderi doğrudan Amr b. Luhay (Amr b. Rebîa) olarak gösterir [T-010-curhum-09, T-010-curhum-15].
   - Buna karşılık *Ahbâru Mekke* (1/95, 100) Cürhüm'ün Sa'lebe b. Amr önderliğindeki Ezd tarafından yenildiğini, Mekke idaresini ve Kâbe hicâbesini ilk alanın **Rebîa b. Hârise (= Luhay)** olduğunu, Füheyre ile evliliğin ve **Amr b. Luhay'ın doğumunun bundan sonra** gerçekleştiğini anlatır [T-010-curhum-12].
   - İbn Hişâm (1/117) ise savaş sonrasında Kâbe'yi ilk devralan yöneticiyi **Amr b. el-Hâris el-Gubşânî** olarak adlandırır ve Amr b. Luhay'ı bu fasılda anmaz [T-010-curhum-07].
5. **Diğer Klasik Süre Kayıtları (Cürhüm Yönetiminin Kendisi):**
   - Geç tarihçi Mes'ûdî (*Mürûcü'z-Zeheb* 1/189), ilk anlatısında Cürhüm'ün Kâbe yönetiminde yaklaşık **300 yıl** kaldığını, ikinci rivayette ise beş Cürhüm kralının sırasıyla **100, 120, 200, 200 ve 40 yıl** (toplam 660 yıl) hüküm sürdüğünü, ancak üçüncü ve dördüncü krallar için daha kısa sürelerin de söylendiğini aktarır [T-010-curhum-18]. Senetsiz ve yuvarlak olan bu rakamlar takvim kurmaya elverişli değildir.

### 1.3. Takvim Çevirisi Tablosu

Olayın kendi tarihi bilinmediği için sabit bir miladî ya da Hicret öncesi çeviri yapılmaz; aşağıda olayın belirsizlik durumu, klasik 300 yıl kaydının yalnızca koşullu aritmetik sonucu ve onaylı kardeş dosya `007-zemzem`'in aralığı ayrı ayrı gösterilmiştir:

| Referans / Kayıt | Miladî Karşılık | Hicret Öncesi (Güneş Yılı) | Hicret Öncesi (Kamerî / Ay Yılı) | Açıklama ve Sınır |
|---|---|---|---|---|
| **Cürhüm'ün Mekke'den Çıkarılması (`010-curhum`)** | **Bilinmiyor** | Hesaplanamaz *(güneş yılı hesabı yapılamaz)* | Hesaplanamaz *(kamerî yıl hesabı yapılamaz)* | Çağdaş belge yok; klasik rivayetler miladî yıl vermez [T-010-curhum-05, T-010-curhum-07, T-010-curhum-12, T-010-curhum-26]. |
| **Koşullu Aritmetik Örnek (tarihleme iddiası değildir)** | Varsayımsal 440–480 eksi 300 güneş yılı = **140–180** *(300 ay yılı sayılırsa: 149–189)* | HÖ yak. **482–442 güneş yılı** *(ay yılı örneğinde: HÖ yak. 473–433 güneş yılı)* | HÖ yak. **497–456 kamerî yıl** *(ay yılı örneğinde: HÖ yak. 488–446 kamerî yıl)* | Yalnız `Feth 6/548` 300 yıl rivayetinin koşullu hesabıdır; 440–480 başlangıcı ve 300'ün yıl türü kanıtsızdır, `Ezrakî 1/100` ise 500 yıl verir [T-010-curhum-05, T-010-curhum-12]. |
| **Zemzem'in Abdülmuttalib'ce Yeniden Kazılması (`007-zemzem`)** | **Yaklaşık 530–560** *(kesin yıl bilinmiyor, atlasın çıkarımı)* | HÖ yak. **92–62 güneş yılı** | HÖ yak. **95–64 kamerî (ay) yılı** | Onaylı `007-zemzem` dosyasıyla uyumludur (Cürhüm'ün kapattığı kuyunun yeniden açılması) [T-010-curhum-06, T-010-curhum-08, T-010-curhum-14]. |

---

## Modül II — Gerçek Coğrafya ve Harita Katmanı (`site/harita/`)

Klasik rivayetler Cürhüm'ün Mekke'ye gelişini, şehir içi hâkimiyet bölüşümünü, savaş alanını, Ebû Kubeys'ten vadiye bakışını ve sürgün yönlerini somut yer adlarıyla anlatır. Ancak bu yer adlarının büyük bölümü erken edebî-tarihî topografya terimleridir ve modern harita ölçüleri içermez. Bu nedenle aşağıdaki tabloda yalnızca Wikidata'dan doğrulanmış bugünkü **Kâbe** ve **Zemzem kuyusu** için modern referans koordinatı verilmiş; diğer noktalar için mesafe ve koordinat uydurulmamıştır.

### 2.1. Kaynaklarda Geçen Yerler ve Konum Sınırları

| Yer Adı | Modern Referans / Koordinat | Mesafe / Ölçüm Durumu | Olaydaki Rolü ve Bağlı Olduğu Kaynak |
|---|---|---|---|
| **Kâbe (Mescid-i Harâm)** | `21.4225° K, 39.826167° D` (modern referans) [T-010-curhum-29] | Merkez referans | Cürhüm'ün yöneticiliğini (`vilâyetü'l-beyt` / `hicâbe`) üstlendiği, sel sonrası 9 arşın yüksekliğinde onardığı (`Amr el-Câdir`), hediye kuyusundan hırsızlık ve İsâf–Nâile ihlalinin anlatıldığı merkez [T-010-curhum-07, T-010-curhum-10, T-010-curhum-11, T-010-curhum-12]. |
| **Zemzem Kuyusu** | `21.422568° K, 39.826524° D` (modern referans) [T-010-curhum-30] | Kâbe yanı | Hâcer'in su mülkiyetini Cürhüm'e vermeden yerleşim izni verdiği kaynak; İbn Hişâm ve Taberî'de iki ceylan ile köşe taşının atılıp kapatıldığı, Ezrakî'nin iki ayrı haberinde önceden kuruyup iki altın ceylan ve Kal'î kılıçların gömüldüğü yer [T-010-curhum-04, T-010-curhum-07, T-010-curhum-12, T-010-curhum-13, T-010-curhum-15]. |
| **Kedâ (Yukarı Giriş) ve Mekke'nin Aşağısı** | İğnesiz *(bu dosyada ölçülmedi)* | Ölçülmedi | *Buhârî* 3364, Cürhüm topluluğunun **Kedâ yolundan** gelip Mekke'nin aşağısına konakladığını söyler (Yemen başlangıcı bu hadiste geçmez) [T-010-curhum-04]. Ezrakî 1/82'de es-Sümeyda'nın aşağıdan ve Kedâ'dan gelenlerden öşür aldığı geçer [T-010-curhum-11]. |
| **Kuaykıân (Yukarı Mekke) ve Ecyâd / Ecyâdeyn (Aşağı Mekke)** | İğnesiz *(bu dosyada ölçülmedi)* | Ölçülmedi | Mudâd b. Amr (Cürhüm) yukarı Mekke'de Kuaykıân'a (Ezrakî 1/85: Kâbe yüzü, Hacerülesved, Makâm, Zemzem çevresi), es-Sümeyda' (Katûrâ; Ya'kūbî ve Mes'ûdî'de Amâlika) aşağı Mekke'de Ecyâd/Ecyâdeyn'e yerleşip öşür alır [T-010-curhum-07, T-010-curhum-11, T-010-curhum-17, T-010-curhum-18]. |
| **Fâdıh ve el-Matâbih Vadisi** | İğnesiz *(bu dosyada ölçülmedi)* | Ölçülmedi | İbn Hişâm 1/112–113'te Cürhüm ile Katûrâ'nın çarpışıp es-Sümeyda'nın öldürüldüğü yer (**Fâdıh**) ve yukarı Mekke'de barış yapılıp yemek pişirilen vadi (**el-Matâbih**; bazı ilim ehli adı Tübba'nın konaklamasına bağlar) [T-010-curhum-07, T-010-curhum-11]. |
| **el-Hacûn ve es-Safâ** | İğnesiz *(bu dosyada ölçülmedi)* | Ölçülmedi | Cürhüm mersiyesinde (*"Sanki Hacûn ile Safâ arasında hiç dost yaşamamış gibi..."*) kaybedilen Mekke yurdunun iki simgesel sınırı [T-010-curhum-07, T-010-curhum-12, T-010-curhum-15]. |
| **Ebû Kubeys Dağı** | İğnesiz *(bu dosyada ölçülmedi)* | Ölçülmedi | Ezrakî 1/96'da Mudâd b. Amr'ın Kanvenâ'dan kaçan develerinin izini sürüp Ecyâd yönünden dağlara tırmanarak çıktığı ve Mekke vadisinde develerinin kesilip yenildiğini izlediği dağ [T-010-curhum-12]. |
| **Batn-ı Merr** | İğnesiz *(bu dosyada ölçülmedi)* | Ölçülmedi | Ezrakî 1/94–95'te kâhine Tarîfe'nin Huzâa'ya gösterdiği konaklama bölgesi ve Hassân b. Sâbit'in şiirinde Huzâa'nın diğer Ezd kollarından ayrıldığı yer [T-010-curhum-12]. |
| **Yemen** | İğnesiz *(bölge adı)* | Ölçülmedi | İbn Hişâm 1/112 ve Ezrakî 1/82, 85'te Cürhüm ve Katûrâ'nın ilk çıktığı ülke; İbn Hişâm 1/114 ve Ezrakî 1/100'de sürgün sonrası dönüş yönü; ayrıca İbn Hişâm 1/116'da ikinci şiirin taşta yazılı bulunduğu söylenen yer [T-010-curhum-07, T-010-curhum-11, T-010-curhum-12]. |
| **Kanvenâ ve Haly** | İğnesiz *(bu dosyada ölçülmedi)* | Ölçülmedi | Ezrakî 1/94'te savaştan çekilen Mudâd b. Amr ve ailesinin yerleştiği, Ezrakî'nin dönemine kadar Cürhüm kalıntılarının bulunduğu söylenen yerleşimler [T-010-curhum-12]; Süheylî 2/19 Kanvenâ'yı Hicaz toprağında anar [T-010-curhum-19]. |
| **Cüheyne Toprağı ve İdam (`إضم`)** | İğnesiz *(bu dosyada ölçülmedi)* | Ölçülmedi | Taberî 2/285'te Cürhüm'den kalanların çekilip bir selin onları götürdüğü Cüheyne toprağı; **İdam** adı Taberî'nin sel nesrinde değil, hemen ardından gelen Ümeyye b. Ebi's-Salt beytinde geçer (Mes'ûdî 1/189 ve Süheylî 2/18 bunu nesre taşır) [T-010-curhum-15, T-010-curhum-18, T-010-curhum-19]. |

### 2.2. Kaynaklara Göre Hareket ve Sürgün Akışları

```mermaid
flowchart LR
    Keda["Kedâ Yolu (Buhârî 3364)<br/>Yemen adı geçmez"] -->|"Mekke'nin aşağısı"| M["Mekke: Kâbe & Zemzem"]
    Yem1["Yemen (İbn Hişâm 1/112, Ezrakî 1/82, 85)"] -->|"Cürhüm (Kuaykıân) & Katûrâ (Ecyâd)"| M
    Marib["Yemen / Me'rib Göçü (Ezrakî 1/92–93)"] -->|"Sa'lebe b. Amr / Ezd (Bekr yok)"| S1["Mekke Çatışması & Cürhüm'ün Çıkarılması"]
    Bekr["Benî Bekr + Gubşân (İbn Hişâm 1/113–114)"] --> S1
    Kelbi["Amr b. Luhay + İsmâiloğulları (Esnâm 1/8) /<br/>Âfet + Amr b. Rebîa (Taberî 2/284)"] --> S1
    M --> S1
    S1 -->|"İbn Hişâm 1/114"| G1["Yemen'e Dönüş"]
    S1 -->|"Ezrakî 1/94 (savaştan çekilen Mudâd)"| G2["Kanvenâ ve Haly"]
    S1 -->|"Taberî 2/285 (kalanlar)"| G3["Cüheyne Toprağı<br/>(sel; Ümeyye beytinde İdam)"]
    G2 -.->|"Kaçan develerin izi (Ezrakî 1/96)"| EK["Ecyâd yönünden Ebû Kubeys"]
```

---

## Modül III — Eşzamanlı Dünya Tarihi Bandı (Kapatıldı — Göreli Sıra)

**Eşzamanlılık bandının kapatılma gerekçesi (`KURALLAR-v3.md` §7):** Cürhüm'ün Mekke'den çıkarılışının miladî yılı ve yüzyılı **bilinmediği** için, olayı belirli bir Roma, Sâsânî veya Himyer hükümdarıyla ya da belirli bir yüzyıl dilimiyle (`~MS 140–350` gibi) eşzamanlı göstermek tarihsel dayanaktan yoksundur [T-010-curhum-05, T-010-curhum-12, T-010-curhum-26]. Bu nedenle bu modülde dış dünya hükümdarlarıyla eşzamanlı bir miladî tablo kurulmamıştır.

Bunun yerine klasik İslam kaynaklarının Mekke tarihini kurarken çizdiği **göreli kronolojik ardışıklık** (kesin yıl verilmeden) aşağıda özetlenmiştir:

| Göreli Evre | Klasik Anlatıdaki Konumu | Süre / Tarih Notu | Dayanak |
|---|---|---|---|
| **1. İbrâhim, Hâcer, İsmâil ve Nâbit** | Zemzem'in çıkışı, Cürhüm'ün Mekke'ye yerleşmesi, Kâbe'nin inşası ve Hz. İsmâil'in ardından oğlu Nâbit'in (Ya'kūbî'de önce Kaydâr rivayeti de var) Kâbe'yi yönetmesi. | Miladî yıl yok | [T-010-curhum-04, T-010-curhum-07, T-010-curhum-11, T-010-curhum-17] |
| **2. Cürhüm Yönetimi** | Nâbit'in ölümünden sonra Mudâd b. Amr'ın (Katûrâ/Amâlika çatışmasının ardından) Kâbe ve Mekke idaresini üstlenmesi; zamanla taşkınlık ve Kâbe malının yenmesi. | Mes'ûdî'de ilk rivayet yak. 300 yıl; ikinci rivayette 5 kral için 100+120+200+200+40 yıl (senetsiz) | [T-010-curhum-07, T-010-curhum-11, T-010-curhum-18] |
| **3. Cürhüm'ün Çıkarılması ve Zemzem'in Kaybolması (`010-curhum`)** | Çeşitli rivayetlere göre Benî Bekr + Gubşân, Ezd/Sa'lebe, Amr b. Luhay + İsmâiloğulları, âfet + Huzâa ya da yalnız karınca âfeti/İsmâiloğulları eliyle Cürhüm döneminin kapanması. | **Tarih bilinmiyor** | [T-010-curhum-05, T-010-curhum-07, T-010-curhum-09, T-010-curhum-12, T-010-curhum-15, T-010-curhum-17, T-010-curhum-18] |
| **4. Huzâa Yönetimi ve Putların Getirilişi (`009-putlarmekke`)** | Kâbe hicâbesinin Huzâa'da kalması; Amr b. Luhay'ın putları ve hayvan adaklarını başlatması (Ezrakî'de önce Luhay yönetir, Amr sonra doğar). | İbn Hacer (İbnü'l-Kelbî'den): 300 yıl; Ezrakî 1/100: 500 yıl (yıl türü belirsiz) | [T-010-curhum-05, T-010-curhum-09, T-010-curhum-12, T-010-curhum-26] |
| **5. Kusay b. Kilâb ve Kureyş (`004-kusay`)** | Huzâa'nın son yöneticisi Huleyl b. Hubeşiyye (veya Ebû Gubşân) sonrası Kâbe yönetiminin Kusay'a geçmesi ve dağınık Kureyş boylarının Mekke'de toplanması. | Geleneksel kuşak hesabıyla Hz. Peygamber'den birkaç kuşak önce | [T-010-curhum-05, T-010-curhum-07, T-010-curhum-12] |
| **6. Zemzem'in Yeniden Kazılması (`007-zemzem`)** | Abdülmuttalib'in rüyayla kuyuyu yeniden kazıp Cürhüm'e nispet edilen gömüyü çıkarması. | Yaklaşık 530–560 (atlasın çıkarımı; kesin yıl bilinmiyor) | [T-010-curhum-06, T-010-curhum-08, T-010-curhum-14] |

---

## Modül IV — Uzun Editoryal Monografi ve Kenar Notları

### 4.1. Cürhüm'ün Mekke'ye Yerleşmesi, Kâbe Yönetimi ve Erken Çatışmalar

Cürhüm kabilesinin Mekke hafızasındaki yeri, sahih hadis geleneğinde doğrudan Hz. İbrâhim, Hâcer ve Hz. İsmâil kıssasıyla başlar. *Sahîh-i Buhârî* 3364'te (Ma'mer'in Eyyûb es-Sahtiyânî ile Kesîr b. Kesîr yollarını birleştirerek Saîd b. Cübeyr aracılığıyla İbn Abbâs'tan aktardığı uzun haberde) Zemzem suyu fışkırdıktan sonra **Kedâ yolundan** gelen bir Cürhüm topluluğu Mekke'nin aşağısına konaklar [T-010-curhum-04]. Bu hadis Yemen çıkışından söz etmez; yalnızca su bulunmadığını bildikleri vadide dönen bir kuş görüp gözcü gönderdiklerini anlatır [T-010-curhum-04]. Suyu bulan Cürhümlüler Hâcer'den yanına yerleşme izni ister; Hâcer ise **"Evet, fakat su üzerinde mülkiyet hakkınız yoktur"** şartıyla izin verir [T-010-curhum-04]. Hz. İsmâil onların arasında büyür, Arapçayı onlardan öğrenir ve büyüyünce onlardan bir kadınla evlenir; Hz. İbrâhim ilk ziyaretinde şikâyetçi bulduğu ilk eşten ayrılmasını ima edince İsmâil onu boşayıp yine Cürhüm'den ikinci bir kadınla evlenir [T-010-curhum-04].

Siyer ve tarih kitapları bu hadiste adı verilmeyen Cürhümlü eş için farklı isimler kaydeder: Ezrakî 1/81'deki İbn İshâk aktarımında **es-Seyyide bint Mudâd b. Amr**, Ezrakî 1/86 ve İbn Sa'd 1/43'teki İbn İshâk rivayetinde **Ri'le bint Mudâd b. Amr**, Ya'kūbî 1/222'de ise **el-Hanfâ bint el-Hâris b. Mudâd** geçer [T-010-curhum-11, T-010-curhum-16, T-010-curhum-17]. İbn Sa'd 1/43'teki Hişâm İbnü'l-Kelbî rivayeti ise Hz. İsmâil'in Cürhümlü eşinden önce Amâlika'dan boşadığı bir eşi bulunduğunu ve Arapçayı ilk konuşanların Ri'le'nin oğulları olduğunu belirtir [T-010-curhum-16]. Cürhüm ile Kureyş'in ataları arasındaki sıhriyet bağı yalnız Hz. İsmâil ile sınırlı kalmaz; İbn Sa'd (1/54), Ya'kūbî (1/233) ve Süheylî (1/387), Kureyş'in atası **Fihr b. Mâlik**'in annesinin de Cürhümlü **Cendele** (bint el-Hâris b. Mudâd veya bint Âmir b. el-Hâris b. Mudâd) olduğunu kaydeder [T-010-curhum-16, T-010-curhum-17, T-010-curhum-19].

Hz. İsmâil'in vefatından sonra Kâbe yönetimini büyük oğlu **Nâbit** (Taberî 2/284'te *Nebt*; Ya'kūbî 1/222'de önce *Kaydâr*, sonra *Nâbit* rivayeti de vardır) üstlenir [T-010-curhum-07, T-010-curhum-15, T-010-curhum-17]. Nâbit de ölünce İsmâiloğulları henüz sayıca az veya küçük yaşta olduklarından Kâbe yönetimi anne tarafından dedeleri olan **Mudâd b. Amr el-Cürhümî**'ye geçer [T-010-curhum-07, T-010-curhum-11, T-010-curhum-15]. İbn Hişâm (1/112–113) ve Ezrakî (1/82–86), Cürhüm ile kuzen kabilesi **Katûrâ**'nın (önderi *es-Sümeyda'*; Ya'kūbî 1/222 ve Mes'ûdî 1/187–189'da *Amâlika / Benî Kerker*) Yemen'den başlarında krallarıyla göçüp su ve ağaçlık gördükleri Mekke'ye yerleştiklerini anlatır [T-010-curhum-07, T-010-curhum-11, T-010-curhum-17, T-010-curhum-18]. Ezrakî 1/85–86'ya göre Cürhüm ve Katûrâ önce Mekke'deki Amâlika'yı Harem'den çıkarır, ardından şehri aralarında bölüşür: Mudâd yukarı Mekke'de (**Kuaykıân**; Ezrakî 1/85'te Kâbe'nin ön yüzü, Hacerülesved, Makâm ve Zemzem çevresi dâhil) oturup yukarıdan girenlerden öşür alır; es-Sümeyda' aşağı Mekke'de (**Ecyâd / Ecyâdeyn**; Kâbe'nin arka yüzü, Yemen ve Batı köşeleri) oturup aşağıdan girenlerden öşür toplar [T-010-curhum-07, T-010-curhum-11].

Kısa süre sonra iki topluluk arasında iktidar rekabeti başlar. İbn Hişâm 1/112–113'te, İsmâil ve Nâbit oğulları Mudâd'ın yanında yer alır; Mudâd silah şıkırtılarıyla Kuaykıân'dan, es-Sümeyda' atlılarıyla Ecyâd'dan çıkarak **Fâdıh** mevkiinde şiddetli bir savaşa tutuşurlar [T-010-curhum-07]. Es-Sümeyda' öldürülür, Katûrâ yenilir (Ya'kūbî 1/222'de es-Sümeyda' Şam'a çekilir) ve iki taraf yukarı Mekke'deki **el-Matâbih** vadisinde barış yaparak Mekke krallığını bütünüyle Mudâd b. Amr'a bırakır [T-010-curhum-07, T-010-curhum-17]. İbn İshâk bu çatışmayı *"iddialarına göre Mekke'deki ilk taşkınlık (bağy)"* diye niteler [T-010-curhum-07] *(Ecyâd ve Kuaykıân etimoloji tartışması için bk. Kenar Notu 4)*. Ezrakî 1/86 ayrıca Cürhüm döneminde bir selin Kâbe'yi yıkması üzerine Cürhüm'ün Kâbe'yi Hz. İbrâhim'in temelleri üzerinde dokuz arşın yüksekliğinde yeniden inşa ettiğini, bazı ilim ehlinin bu duvarı (*cidâr*) yapan kişiyi **Amr el-Câdir** (soyunu da *Benî'l-Cedere*) diye andığını kaydeder (Süheylî 1/416 bu kişinin Cürhüm'e damat olan Âmir b. Amr olduğunu belirtir) [T-010-curhum-11, T-010-curhum-19]. İsmâiloğulları ise hem dayılarına duydukları akrabalık saygısından hem de Harem'de kan dökülmesinden çekindikleri için Cürhüm'ün yönetimine uzun süre ilişmez, Mekke daralınca yarımadanın dört yanına yayılırlar [T-010-curhum-07, T-010-curhum-11].

### 4.2. Zulüm, Kâbe Mallarının Çalınması, İsâf–Nâile ve Mudâd'ın Hutbesi

Erken İslam tarihçiliği Cürhüm'ün Mekke'den çıkarılışını siyasî bir iktidar değişiminden önce **Harem hukukunun çiğnenmesine verilen ilahî ve tarihî bir karşılık** olarak kurar [T-010-curhum-07, T-010-curhum-11, T-010-curhum-12, T-010-curhum-15]. Ezrakî 1/80'de Katâde aracılığıyla aktarılan bir sözde Hz. Ömer'in Kureyş'i şöyle uyardığı bildirilir: *"Sizden önce bu Beyt'in yöneticileri Tasm'dı; hakkını hafife aldılar, hürmetini helal saydılar; Allah onları helak etti. Sonra onların ardından Cürhüm yönetti; hakkını hafife aldılar, hürmetini helal saydılar; Allah onları da helak etti. Sakın onu hafife almayın, hürmetine saygı gösterin."* [T-010-curhum-11].

Klasik metinlerde Cürhüm'e yöneltilen suçlamalar dört başlıkta toplanır:
- **Dışarıdan gelenlere ve hacılara zulüm:** İbn Hişâm 1/113–114, Ezrakî 1/90 ve Taberî 2/284, Cürhümlülerin Mekke'ye dışarıdan gelen kimselere ve tüccarlara haksızlık etmeye başladığını yazar [T-010-curhum-07, T-010-curhum-12, T-010-curhum-15].
- **Kâbe hediyelerinin çalınması ve beş hırsız olayı:** Cürhüm, Kâbe'ye sunulan malları gizli açık yemeye başlar [T-010-curhum-07, T-010-curhum-12, T-010-curhum-15]. Ezrakî 1/87–88'e göre o gün çatısız olan Kâbe'nin içinde hediyelerin atıldığı bir kuyu bulunuyordu; beş Cürhümlü bunu soymak için sözleşti, dördü köşelerde beklerken içeri inen beşinci kişi baş aşağı düşüp öldü, diğer dördü kaçtı. Bunun üzerine Allah'ın sırtı siyah, karnı beyaz, başı oğlak başı gibi bir **yılan** gönderdiği ve bu yılanın Kureyş'in Kâbe'yi yeniden inşasına kadar **beş yüz yıl** Kâbe'yi koruduğu aktarılır (Süheylî 2/17 de benzer biçimde tek bir hırsızın üzerine taş düştüğünü ve yılanın yaklaşık 500 yıl kaldığını yazar) [T-010-curhum-11, T-010-curhum-19] *(bk. Kenar Notu 5)*.
- **İsâf ile Nâile olayı (ayrı senet ve nesep ayrılıkları):** *Kitâbü'l-Esnâm* 1/9, bu haberi önceki Cürhüm savaşı pasajından ayrı bir zincirle (**Ebü'l-Münzir Hişâm ← el-Kelbî ← Ebû Sâlih ← İbn Abbâs**) aktarır [T-010-curhum-10]. Bu zincire göre Yemen'de birbirine âşık olan Cürhümlü **İsâf b. Ya'lâ** ile **Nâile bint Zeyd**, hac için Mekke'ye gelip Kâbe'de kimsenin bulunmadığı bir anda zina edince iki taşa dönüşürler; halk onları dışarı çıkarıp diker, zamanla Huzâa, Kureyş ve diğer hacılar onlara tapmaya başlar [T-010-curhum-10]. Ezrakî 1/88 ise bu olayı "bazı ilim ehli"ne dayandırarak iki taşı ibret için Safâ ve Merve'ye diktiklerini, sonradan Amr b. Luhay'ın tapınmaya çağırdığını, Kusay'ın ise onları Zemzem yakınına taşıdığını yazar; ayrıca neseplerini **İsâf b. Bağâ / Nâile bint Zi'b** ve güvendiği **Abdurrahman b. Ebi'z-Zinâd**'dan **İsâf b. Süheyl / Nâile bint Amr b. Zi'b** diye kaydeder ve *"bazı ilim ehline göre Kâbe'de zina etmemiş, yalnızca öpmüştür"* ayrılığını da düşer [T-010-curhum-11]. Taberî 2/284 olayı Cürhüm'ün ahlâkî çöküşünün zirvesi olarak anarken, Mes'ûdî 1/189 onların taşlaşmış insanlar değil, o iki kişinin adıyla sonradan yontulmuş iki taş olabileceği görüşünü de ekler [T-010-curhum-15, T-010-curhum-18].
- **Mudâd b. Amr'ın hutbesi ve kabilenin kibri:** Ezrakî 1/90–92'de (ve daha kısa bir biçimiyle 1/86–87'de) **Mudâd b. Amr b. el-Hâris b. Mudâd b. Amr**, kavminin karşısına geçip Hûd, Sâlih ve Şuayb kavimlerinin yanı sıra kendilerinden önce Harem'de taşkınlık yapan Tasm, Cedîs ve Amâlika'nın karınca (*ez-zerr*), kuraklık (*el-cedb*) ve kılıçla nasıl çıkarıldığını hatırlatarak onları *"Harem'de zulümle ilhaddan"* sakındırır [T-010-curhum-11, T-010-curhum-12]. Kavminden **Müczi'** (1/87'de *Mücdi'*) adlı biri *"Bizi kim çıkarabilir? Arapların en güçlüsü, adamca ve silahça en kalabalığı biz değil miyiz?"* diye karşılık verince Mudâd *"Emir geldiğinde bu sözleriniz boşa çıkar"* der [T-010-curhum-11, T-010-curhum-12].

### 4.3. Savaş, İttifaklar ve İktidarın Devri: Kaynakların Ayrı Anlatıları

Cürhüm'ün Mekke'den kimin eliyle çıkarıldığı ve Kâbe yönetimini ilk kimin devraldığı konusunda erken kaynaklar tek bir anlatıda birleşmez. Özellikle Füheyre ve Luhay soyları ile İsmâiloğullarının savaşta oynadığı rol her metinde farklı kurulur; bu yüzden anlatılar birbirine karıştırılmadan ayrı ayrı okunmalıdır:

#### 1. İbn İshâk / İbn Hişâm Çizgisi (`1/113–114, 117`): Benî Bekr + Gubşân İttifakı ve Yalnız Gubşân'ın Yönetimi
İbn Hişâm'ın Ziyâd el-Bekkâî aracılığıyla İbn İshâk'tan aktardığı anlatıda Cürhüm'ün zulmünü ve Kâbe malını yemesini gören Kinâne'ye bağlı **Benî Bekr b. Abdümenât** ile Huzâa'nın **Gubşân** kolu birleşip savaş ilan eder; yapılan çarpışmada iki müttefik Cürhüm'ü yenip Mekke'den sürer [T-010-curhum-07]. Ancak savaş sonrasında Kâbe'nin yönetimini **Benî Bekr olmaksızın yalnız Gubşân kolu** üstlenir (`وليت البيت دون بني بكر بن عبد مناة`) [T-010-curhum-07]. Bu kol adına yönetimi elinde tutan kişi **Amr b. el-Hâris el-Gubşânî**'dir — dikkat edilmelidir ki İbn Hişâm onu savaşın komutanı olarak değil, savaş sonrasında Kâbe'yi yöneten kişi olarak anar [T-010-curhum-07]. İbn İshâk, o dönemde **Kureyş'in Mekke içinde birleşmiş bir güç olmayıp Kinâne kabilesi içinde dağınık çadırlar, küçük topluluklar ve ayrı aileler (`حلول وصرم وبيوتات متفرقون في قومهم من بني كنانة`) hâlinde yaşadığını** kaydeder [T-010-curhum-07]. Huzâa, Kâbe yönetimini kuşaktan kuşağa sürdürerek son yöneticileri **Huleyl b. Hubeşiyye b. Selûl b. Ka'b b. Amr el-Huzâî**'ye (İbn Hişâm notu: *Hubeşiyye b. Selûl* de denir) ulaştırır; Kusay b. Kilâb onun kızı Hubbâ ile evlenerek Kureyş iktidarına giden yolu açar [T-010-curhum-07].

#### 2. Ezrakî Çizgisi (`1/92–100`, Osman b. Sâc ← el-Kelbî ← Ebû Sâlih): Me'rib Kehaneti, Üç Günlük Savaş, Luhay'ın İktidarı ve Sonraki Evlilik
Ezrakî'nin naklettiği bu geniş anlatıda **Benî Bekr savaşta yer almaz** ve olay örgüsü Yemen'den gelen Ezd göçüyle başlar [T-010-curhum-12]. Kâhine **Tarîfe**, Me'rib Seddi yıkılmadan **önce** kehanetinde seddin yıkılıp Arim selinin iki bahçeyi harap edeceğini görerek durumu **Amr b. Âmir Müzeykıyâ**'ya bildirir; bunun üzerine Amr mallarını satıp kavmiyle kuzeye doğru yola çıkar [T-010-curhum-12]. Mekke'ye yaklaştıklarında **Sa'lebe b. Amr b. Âmir**, Cürhüm'e elçi gönderip Şam'a ve doğuya yollayacakları keşifçiler dönene dek **bir yıl (`حولا`)** geçici konaklama izni ister [T-010-curhum-12]. Cürhüm *"Meralarımızı ve sularımızı daraltırsınız, komşuluğunuza ihtiyacımız yok"* diyerek kibirle reddedince Sa'lebe, ister rızayla ister zorla bir yıl kalacağını, savaşır ve galip gelirse onları Harem'den tamamen çıkaracağını bildirir [T-010-curhum-12].

Bunun üzerine patlak veren çarpışma **üç gün (`ثلاثة أيام`)** sürer ve Cürhüm ağır bir yenilgiye uğrar; yalnız kaçabilen az sayıda kişi kurtulur [T-010-curhum-12]. Kavmini önceden uyaran **Mudâd b. Amr b. el-Hâris** savaşa katılmaz (`اعتزل`) ve çocukları ile ev halkını alıp **Kanvenâ ve Haly**'e çekilir [T-010-curhum-12]. Sa'lebe b. Amr ve ordusu Mekke ile çevresinde **bir yıl (`حولا`)** ikamet eder; ancak daha önce bilmedikleri **humma (`الحمى`)** hastalığına yakalanınca kâhine Tarîfe'ye başvururlar [T-010-curhum-12]. Tarîfe'nin sözüyle Ezd topluluğu dağılır: bir kol **Umman'a** (Ezd-i Umman), bir kol **Batn-ı Merr'deki** erâk ağaçları bölgesine (**Huzâa**), **Evs ve Hazrec** hurmalıklı **Yesrib'e** (Medine), Âl Cefne/**Gassân** Şam'daki **Busrâ ve Uveyr'e**, Âl Cezîme el-Ebraş ise **Irak'a** yönelir [T-010-curhum-12]. Mekke'de ayrılıp kalan (**Huzâa**) topluluğun başında **Rebîa b. Hârise b. Amr b. Âmir — yani Luhay —** bulunur ve **Mekke idaresi ile Kâbe hicâbesini ilk alan kişi Luhay olur** (`فأقام بها ربيعة بن حارثة بن عمرو بن عامر، وهو لحي، فولي أمر مكة، وحجابة الكعبة`) [T-010-curhum-12].

Ezrakî 1/96, savaşta tarafsız kalan iki grubun gördüğü muameleyi çarpıcı biçimde karşılaştırır: Savaşın dışında kalan **İsmâiloğulları** Huzâa'ya gelip Mekke'de ve çevresinde oturma izni istediklerinde Huzâa onlara **izin verir**; buna karşılık aynı şekilde savaştan uzak durmuş olan **Mudâd b. Amr**, kavmini uyardığını ve savaşa katılmadığını ileri sürerek Mekke'ye dönme ve komşuluk izni istediğinde Huzâa talebi **kesin olarak reddeder**, Cürhüm'ü Harem'in tamamından sürer ve Harem'e yaklaşan her Cürhümlünün kanının helal sayıldığını ilan eder [T-010-curhum-12] *(bu pasajdaki baba–oğul adı gerilimi için bk. Kenar Notu 3)*.

Ezrakî 1/100'de evlilik ve Amr b. Luhay'ın doğumu bütün bu savaş ve sürgünden **sonra** gelir: Mekke'ye yerleşen **Luhay (Rebîa b. Hârise)**, Cürhüm kralı ailesinden **Füheyre bint Âmir b. Amr b. el-Hâris b. Mudâd b. Amr** ile evlenir ve bu evlilikten **Amr b. Luhay** doğar [T-010-curhum-12]. Amr büyüyünce cömertliği ve nüfuzuyla Araplar arasında sözü yasa sayılan bir önder olur, Hübel'i el-Cezîre'deki Hît'ten getirip Kâbe'ye diker ve İbrâhim dinini değiştirir; bunun üzerine Mekke'de hâlâ İbrâhim ve İsmâil dini üzere bulunan **Cürhümlü bir şair** ona *"Ey Amr, Mekke'de zulmetme; orası haram beldedir, Âd ve Amâlika'ya ne olduğunu sor"* dizeleriyle itiraz edince Amr o Cürhümlüyü de Mekke'den çıkarır (adam Medine taraflarındaki bir kaleye çekilip Mekke özlemiyle şiir söyler) [T-010-curhum-12]. Ezrakî bu faslı Huzâa'nın **500 yıl** (Huleyl b. Hubeşiyye'ye dek) Kâbe'yi koruduğu, hiçbir malına el sürmediği ve **Amr b. el-Hâris b. Amr el-Gubşânî**'nin Cürhüm'ü taşlayan dört dizelik receziyle bitirir [T-010-curhum-12].

#### 3. *Kitâbü'l-Esnâm* (`1/8`) ve *Fethu'l-bârî* (`6/548`): Füheyre / Kam'a Ayrımı ve İsmâiloğulları Desteği
Hişâm İbnü'l-Kelbî'nin *Kitâbü'l-Esnâm* (1/8) anlatısı, Ezrakî'deki sıranın aksine Cürhüm'ü doğrudan **Amr b. Luhay**'ın çıkardığını söyler [T-010-curhum-09]. Metne göre Amr b. Luhay'ın annesi **Füheyre bint Amr b. el-Hâris**'tir — ancak metin hemen ardından alternatif bir anne soyu daha verir: **Kam'a bint Mudâd el-Cürhümî** (`ويقال قمعة بنت مضاض الجرهمي`) [T-010-curhum-09]. *Esnâm* 1/8'de o sırada Kâbe'yi yöneten kişinin lafzı **el-Hâris**'tir (`وكان الحارث هو الذي يلي أمر الكعبة`); Amr b. Luhay büyüyünce onunla yönetim çekişmesine girer (`نازعه في الولاية`) ve **İsmâiloğullarının desteğiyle Cürhüm'le savaşır** (`وقاتل جرهما ببني إسماعيل`), onları Kâbe'den ve Mekke toprağından sürüp hicâbeyi devralır [T-010-curhum-09].

İbn Hacer (*Fethu'l-bârî* 6/548) aynı İbnü'l-Kelbî geleneğine dayanmakla birlikte iki noktada farklılaşır: Anneyi **Füheyre bint Amr b. el-Hâris b. Mudâd el-Cürhümî**, babası Amr'ı son Cürhüm yöneticisi ve Amr b. Luhay'ı onun anne tarafından torunu (`sıbt`) diye verir; aralarında Cürhüm sürülünceye kadar savaşlar çıktığını ve Huzâa'nın 300 yıl yönettiğini yazar — **ancak *Esnâm* 1/8'de açıkça yer alan İsmâiloğulları desteği *Feth* 6/548 pasajında geçmez** [T-010-curhum-05, T-010-curhum-09]. Ayrıca ne *Esnâm* 1/8'de ne de *Feth* 6/548'de "dayılarla savaş" ifadesi vardır [T-010-curhum-05, T-010-curhum-09]. *(Paket 06'daki "Feth 6/548'de savaş değil akrabalık öne çıkar" özeti de eksiktir; çünkü pasajda "aralarında savaşlar çıktı" ibaresi açıkça bulunur [T-010-curhum-05].)*

#### 4. *Târîhu't-Taberî* (`2/283–286`, Hişâm ← el-Kelbî): İlâhî Âfet, Benî Kusay İtirazı ve Mudar'da Kalan Hac Görevleri
Taberî, Kureyş'in Kâbe inşasını anlattığı `İbn Humeyd ← Seleme ← İbn İshâk` pasajının ardından `2/283`'te yeni bir aktarım başlangıcıyla (`فيما حدثت عن هشام بن محمد، عن أبيه` — kendisine adı verilmeyen yolla Hişâm b. Muhammed'den, onun babasından) Kâbe'nin iki ceylanı ve Cürhüm tarihine geçer [T-010-curhum-15]. Buna göre Cürhüm'ün zulmü ve İsâf–Nâile fuhşu üzerine Allah önce onlara **burun kanaması (`الرعاف`) ve karınca (`النمل`)** âfetini gönderip çoğunu kırar [T-010-curhum-15]. Ardından Yemen göçüyle Tihâme'ye yerleşen Huzâa, **Amr b. Rebîa b. Hârise** önderliğinde (annesi burada **Füheyre bint Âmir b. el-Hâris b. Mudâd** diye adlandırılır) kalan Cürhümlüleri çıkarmak için toplanıp savaşır [T-010-curhum-15].

Savaş sonrasında Taberî `2/285–286`, başka hiçbir tekil pasajda bu yoğunlukta bir araya gelmeyen üç kritik kayıt ekler [T-010-curhum-15]:
1. **Benî Kusay İtirazı:** Huzâa adına Kâbe yönetimini **Amr b. Rebîa**'nın üstlendiğini kaydettikten hemen sonra, **Kusayoğullarının buna itiraz ederek** *"Hayır, Kâbe'yi Amr b. el-Hâris el-Gubşânî yönetti"* (`وقال بنو قصي: بل وليه عمرو بن الحارث الغبشاني`) dediklerini aktarır [T-010-curhum-15].
2. **el-Gubşânî'nin İki Ayrı Şiir Parçası:** Taberî, el-Gubşânî'nin iki ayrı sözünü nakleder — birincisi: *"Cürhüm'den sonra Beyt'i biz yönettik; onu her azgın ve mülhidden koruyup imar etmek için"* (`ونحن ولينا البيت من بعد جرهم / لنعمره من كل باغ وملحد`); ikincisi: *"Kuşu ve yaban hayvanı dokunulmaz olan haram vadi; biz onun yöneticileriyiz, ona hıyanet etmeyiz"* (`واد حرام طيره ووحشه / نحن ولاته فلا نغشه`) [T-010-curhum-15].
3. **Mudar Kabilelerinde Kalan Üç Hac Görevi:** Huzâa Kâbe idaresini alsa da üç hac yetkisi Mudar boylarında kalmıştır: (i) Arafat'tan ayrılma izni (**icâze**): **el-Gavs b. Mürr (Sûfe)** kolundaydı; vakit gelince Araplar *"Ecîzî Sûfe!"* derdi; (ii) Müzdelife'den (*Cem'*) Kurban Bayramı sabahı Mina'ya hareket (**ifâza**): **Benî Zeyd b. Advân**'daydı, sonuncusu **Ebû Seyyâre Umeyle b. el-A'zel** oldu; (iii) Haram ayları erteleme (**nesî'**): Benî Mâlik b. Kinâne'den **el-Kalemmes** (Huzeyfe b. Fukaym) soyundaydı, İslam geldiğinde sonuncusu **Ebû Sümâme Cünâde b. Avf**'tı ve İslam nesî'yi kaldırdı [T-010-curhum-15].

#### 5. Karşıt Geç Tarih Çizgileri: Ya'kūbî (`1/222`) ve Mes'ûdî (`1/189`)
Üçüncü ve dördüncü hicrî yüzyıl derlemeleri rivayet yelpazesinin ne kadar geniş olduğunu gösterir:
- **Ya'kūbî (`1/222`):** Sekiz Cürhüm kralının adını sıraladıktan sonra (sonuncusu *el-Hâris b. Mudâd b. Amr*), Cürhüm'ün taşkınlığı üzerine Allah'ın **karınca (`الذر`)** göndererek onları son ferdine dek helak ettiğini yazar; Huzâa savaşına yer vermez ve Cürhüm günlerinde dahi Kâbe idaresinin İsmâiloğullarında (*Emîn → Yeşcüb → el-Hemeysa' → Üded → Adnân*) kaldığını, Cürhüm'ün Üded devrinde helak olduğunu savunur [T-010-curhum-17].
- **Mes'ûdî (`1/189`):** Burun kanaması ve karınca âfetinin ardından çoğalıp güçlenen **İsmâiloğullarının** bizzat dayıları olan Cürhüm'ü Mekke'den çıkardığını ve Kâbe yönetiminin önce **İyâd b. Nizâr**'a geçtiğini, sonra Mudar ile İyâd arasında savaşlar çıkıp İyâd'ın Irak'a göçtüğünü aktarır [T-010-curhum-18].

### 4.4. Zemzem'in Kapatılması ve Kâbe Eşyalarının Gömülmesi (Dört Rivayet ve `007-zemzem` Uyumu)

Cürhüm'ün Mekke'den ayrılışıyla Zemzem kuyusunun kaybolması arasındaki bağ, erken kaynaklarda **dört ayrı rivayet katmanında** anlatılır; özellikle Ezrakî'nin iki ayrı cildindeki iki gömü haberi birbirinden ayrılmalı ve onaylı `007-zemzem` (~530–560) metnindeki kazı rivayetleriyle birlikte değerlendirilmelidir:

1. **İbn Hişâm (`1/111, 114` — İbn İshâk):** `1/111`'de Zemzem'in Cürhüm Mekke'den göçerken kapatıldığını (`وكانت جرهم دفنتها حين ظعنوا من مكة`) belirtir. `1/114`'teki gömü cümlesinde ise yenilen **Amr b. el-Hâris b. Mudâd el-Cürhümî**, **Kâbe'nin iki ceylanı ile köşe taşını (`بغزالي الكعبة وبحجر الركن`)** alıp Zemzem'e gömer (`فدفنها في زمزم`) ve kavmiyle Yemen'e gider [T-010-curhum-07]. **Bu gömü cümlesinde ceylanlar için "altın" sıfatı ve kılıç/zırh geçmez.**
2. **Taberî (`2/284–285` — Hişâm ← el-Kelbî):** Yenilgiyi hisseden **Âmir b. el-Hâris**, **Kâbe'nin iki ceylanı ile köşe taşını (`بغزالي الكعبة وحجر الركن` — yine altın sıfatı yoktur)** çıkararak *"Allah'ım, Cürhüm Senin kullarındır; insanlar sonradan gelmedir, onlar ise Senin eski sakinlerindir; belden eskiden onlarla şenlendi"* diyerek tövbe diler [T-010-curhum-15]. Tövbesi kabul edilmeyince iki ceylanı ve köşe taşını Zemzem'e atıp **kuyuyu kapatır** (`فألقى غزالي الكعبة وحجر الركن في زمزم، ثم دفنها`) [T-010-curhum-15].
3. **Ezrakî'nin Birinci Gömü Haberi (`1/92` — Osman b. Sâc ← el-Kelbî ← Ebû Sâlih):** Burada Zemzem suyu Cürhüm'ün taşkınlıkları yüzünden daha savaştan önce kuruyup gitmiş, kuyunun yeri silinip belirsizleşmiştir (**seller bu haberde anılmaz**). Kavminin Kâbe malını gizli açık çaldığını gören **Mudâd b. Amr b. el-Hâris b. Mudâd**, karanlık bir gecede birkaç oğluyla birlikte eski Zemzem yerini derinlemesine kazıp **Kâbe'deki iki altın ceylanı (`غزالين كانا في الكعبة من ذهب`) ve Kal'î kılıçları (`وأسياف قلعية`)** gömer [T-010-curhum-12]. Köşe taşı (*hacerü'r-rükn*) bu haberde geçmez.
4. **Ezrakî'nin İkinci Gömü Haberi (`2/41` — `"وقال بعض أهل العلم"`, adı verilmeyen ilim ehli):** Onaylı `007-zemzem` dosyasının 105. satırında özetlenen haber budur. Bu ayrı rivayette Cürhüm'ün zulmü üzerine Zemzem suyu kesilir, **çağlar boyunca üzerinden seller (`السيول`) geçerek** kuyunun yerini örter; kavmini uyaran ancak sözünü dinletemeyen kişi Mudâd değil **Amr b. el-Hâris b. Mudâd b. Amr**'dır. Eşyaları kavminden korktuğu için gece gizlice Zemzem yerine kazıp gömer; gömülenler yine **iki altın ceylan ve Kal'î kılıçlardır** (köşe taşı burada da yoktur) [T-010-curhum-13].

**`007-zemzem` (~530–560) Kazı Buluntularıyla Çapraz Karşılaştırma:** Yüzyıllar sonra Abdülmuttalib'in Zemzem'i kazarken çıkardığı eşyalar konusunda da kaynaklar tek sesli değildir:
- **İbn Hişâm (`1/146` — İbn İshâk'ın adsız anlatımı, `007` T04):** **İki altın ceylan** (Cürhüm'ün gömdüğü iki ceylan olarak tanımlanır), **Kal'î kılıçlar ve zırhlar** çıkar (`غزالين من ذهب ... وأسيافا قلعية وأدراعا`); Hübel yanında altı okla çekilen kurada ceylanlar Kâbe'ye, kılıçlar ve zırhlar Abdülmuttalib'e düşer [T-010-curhum-08].
- **Ezrakî (`2/46–47` — girişte Ali adını anan İbn İshâk anlatımı, `007` T08):** **İki altın ceylan, Kal'î kılıçlar, zırhlar ve silahlar** çıkar; bir ceylan Kâbe kapısına işlenir, öteki Kâbe içindeki çukura (*cübb*) konur [T-010-curhum-14].
- **Abdürrezzâk (`5/315`, no. 9718) ve Ezrakî (`2/43` — Ma'mer ← Zührî, `007` T07):** **Yalnız kılıçlar** (`سيوفا دفنت في زمزم`) çıkar; ne ceylan ne zırh anılır, Abdülmuttalib bunları doğrudan *"Allah'ın evinindir"* diyerek Kâbe'ye ayırır [T-010-curhum-06, T-010-curhum-14].
- **Mes'ûdî (`1/219`):** İki incili altın ceylan, yedi Kal'î kılıç ve yedi zırh sayar [T-010-curhum-18].

Görüldüğü üzere, İbn Hişâm `1/114` ve Taberî `2/284–285`'te gömüldüğü söylenen **köşe taşı (`حجر الركن`)** sonraki kazı listelerinin hiçbirinde yer almaz; buna karşılık `İbn Hişâm 1/146`'daki zırhlar gömü haberlerinin hiçbirinde geçmez [T-010-curhum-07, T-010-curhum-08, T-010-curhum-12, T-010-curhum-13, T-010-curhum-15]. Ancak sonraki buluntu listesi, köşe taşının arada kesintisiz Kâbe duvarında kaldığını tek başına kanıtlamadığı gibi, bu fark nedeniyle Ezrakî kolu da İbn Hişâm/Taberî kolundan otomatik olarak daha üstün sayılmaz; iki rivayet kümesi kendi iç yapılarıyla yan yana korunur [T-010-curhum-24, T-010-curhum-25].

### 4.5. Sürgün Sonrası Akıbet, Ebû Kubeys Sahnesi ve Ağıtların Karşılaştırması

Cürhüm'ün Mekke'den çıkarılış sonrası akıbeti üç farklı güzergâhta anlatılır:
- **Yemen'e dönüş (`İbn Hişâm 1/114`):** Amr b. el-Hâris ve beraberindekiler Yemen'e giderler; Mekke'den ve krallığından ayrıldıkları için büyük bir kedere kapılırlar [T-010-curhum-07].
- **Kanvenâ ve Haly'e çekilme + Ebû Kubeys sahnesi (`Ezrakî 1/94, 96–100`):** Savaşa girmeyen Mudâd b. Amr ve ailesi **Kanvenâ ve Haly**'e yerleşir; Ezrakî kendi zamanına dek Cürhüm kalıntılarının orada bulunduğunu söyler [T-010-curhum-12]. Dönüş izni Huzâa'ca reddedilen Mudâd'ın develeri bir gün Kanvenâ'dan Mekke'ye özlem duyup kaçar; Mudâd izlerini sürerek Mekke'ye girdiklerini görür, **Ecyâd yönünden dağlara tırmanıp Ebû Kubeys'e çıkar** ve Mekke vadisinde develerinin kesilip yenildiğini seyreder [T-010-curhum-12]. Aşağı inerse öldürüleceğinden korkup ailesine geri döner; **Ezrakî kolunda ünlü *Hacûn–Safâ* ağıtının söylendiği bağlam tam olarak bu Ebû Kubeys sahnesidir** [T-010-curhum-12] (Süheylî 2/19 aynı olayı *el-Hâris b. Mudâd* adına anlatır ve bunun Araplarda *"el-Hâris b. Mudâd'ın gurbeti"* diye darbımesel olduğunu kaydeder [T-010-curhum-19]).
- **Cüheyne toprağında sel ve Ümeyye b. Ebi's-Salt'ın beyti (`Taberî 2/285`):** Taberî'nin nesri, sağ kalan Cürhümlülerin **Cüheyne toprağından bir yere** çıktıklarını ve orada bir selin gelip onları götürdüğünü söyler (`إلى أرض من أرض جهينة، فجاءهم سيل أتي فذهب بهم`); **İdam (`إضم`) vadisinin adı bu nesir cümlesinde değil, hemen ardından tanık olarak getirilen Ümeyye b. Ebi's-Salt'ın beytindedir:** *"Cürhüm çağlar boyu Tihâme'yi yurt tuttu / Sonra İdam seli onların topluluğunu sürükleyip götürdü"* (`وجرهم دمنوا تهامة في الدهر / فسالت بجمعهم إضم`) [T-010-curhum-15]. Mes'ûdî (1/189) ve Süheylî (2/18) daha sonra İdam adını doğrudan nesre taşır; Süheylî 2/18–19 ayrıca Kâbe'yi tavaf ederken görülen son Cürhümlü kadının Hayber yolunda karıncalar (`ez-zerr`) tarafından öldürüldüğü rivayetini ekler [T-010-curhum-18, T-010-curhum-19].

**İki Meşhur Şiirin Metinsel Farkları:** Klasik kaynakların Cürhüm'ün son önderine nispet ettiği iki mersiye arasında şair adı, uzunluk, beyit sırası ve lafız bakımından önemli ayrılıklar vardır:
1. **Şair adı ve "büyük Mudâd" ayrımı:** İbn Hişâm 1/114 şairi **Amr b. el-Hâris (b. Amr) b. Mudâd** diye verir ve hemen ardından **`وليس بمضاض الأكبر`** (*"büyük Mudâd değildir"*) notunu düşer [T-010-curhum-07]. Taberî 2/285 şairi **Âmir b. el-Hâris**, Ezrakî 1/96–97 **Mudâd b. Amr b. el-Hâris b. Mudâd**, Mes'ûdî 1/189 ve Süheylî 2/19 ise **el-Hâris b. Mudâd (el-Asgar)** diye adlandırır [T-010-curhum-12, T-010-curhum-15, T-010-curhum-18, T-010-curhum-19].
2. **Birinci mersiye (`Hacûn–Safâ`) — kesinti, lafız ve içerik farkı:**
   - İbn Hişâm `1/114–115` (16 beyit) ilk iki beyitte ağlayan bir kadının sorusunu (*"Sanki Hacûn ile Safâ arasında hiç dost yaşamamış gibi..."*), üçüncü beyitte ise şairin cevaba girişini (*"Göğsümün kanatları arasında çırpınan bir kuş gibi çarpan kalple ona dedim ki"*) verir; dolayısıyla *"Sanki Hacûn..."* ile *"Hayır, bizdik..."* beyitleri peş peşe değil, aralarında bu giriş beytiyle yer alır [T-010-curhum-07].
   - Cevap beytinde İbn Hişâm `1/115` ve Ezrakî `1/97` **`فَأَزَالَنَا`** (*"bizi giderdi/sürdü"*) okurken, Taberî `2/285` (yalnız 2 beyit) ve Mes'ûdî `1/189` (5 beyit) **`فَأَبَادَنَا`** (*"bizi yok etti"*) okur [T-010-curhum-07, T-010-curhum-12, T-010-curhum-15, T-010-curhum-18].
   - İbn Hişâm `1/115–116` metninde şair, **Nâbit'in ardından Kâbe'nin yöneticileri olduklarını** (`وكنا ولاة البيت من بعد نابت`) ve **bilinen en hayırlı kişiyle (Hz. İsmâil) evlilik/sıhriyet kurduklarını** (`ألم تنكحوا من خير شخص علمته / فأبناؤه منا ونحن الأصاهر`) vurgular; **İbn Hişâm `1/116`'da açıkça `"فأبناؤه منا"` ibaresinin İbn İshâk dışından geldiğini (`قال ابن هشام: قوله «فأبناؤه منا»، عن غير ابن إسحاق`) not eder** [T-010-curhum-07]. Taberî `2/284` bu beyti `"وصاهرنا من أكرم الناس والدا / فأبناؤه منا ونحن الأصاهر"` lafzıyla aktarır [T-010-curhum-15].
   - Ezrakî `1/97–99` bu mersiyenin **19 beyitlik daha uzun** bir şeklini verir (Vâsıt, Zü'l-Erâke, sürgün yurdunda kurt uluması, Ciyâd ve Mina vadisine özlem beyitleriyle) [T-010-curhum-12].
3. **İkinci şiir (`يا أيها الناس / الحي سيروا`) — muhatap, Yemen taşı ve beyit sırası:**
   - İbn Hişâm `1/116`, bu şiirin **Benî Bekr, Gubşân ve Cürhüm'den sonra Mekke'ye yerleşen yeni sakinlere** hitap ettiğini yazar (`يذكر بكرا وغبشان، وساكني مكة الذين خلفوا فيها بعدهم`) ve 3 beyit aktarır: (1) `يا أيها الناس سيروا...`, (2) `حثوا المطي...`, (3) `كنا أناسا كما كنتم...` [T-010-curhum-07].
   - İbn Hişâm `1/116`, kendisi için yalnız bu üç beytin sahih göründüğünü ekler ve bazı şiir âlimlerinden bunların Arapların ilk şiiri olduğu ve Yemen'de bir taşta yazılı bulunduğu bilgisini aktarırken **o kişinin şair adı vermediğini (`ولم يسم لي قائلها`)** açıkça belirtir [T-010-curhum-07].
   - **Taberî `2/285`**, 3 beyti **farklı sırada** verir: 2. ve 3. beyitler yer değiştirmiştir (`كنا أناسا...` önce, `حثوا المطي...` sonra gelir) [T-010-curhum-15].
   - **Ezrakî `1/99–100`** ise şiiri `يا أيها الحي سيروا` açılışıyla ve **8 beyitlik daha uzun** bir biçimde (zulüm sebebiyle helak uyarısı ve önceki kavimlerden ibret alma beyitleriyle) nakleder [T-010-curhum-12].

### 4.6. Siyer İçin Anlamı

Cürhüm'ün Mekke'den çıkarılması, İslam öncesi Mekke anlatısında üç temel dönüm noktasını birbirine bağlar: (1) Hz. İsmâil ile sıhriyet bağı kuran ilk Kâbe koruyucuları sahneden çekilir ve **Huzâa dönemi** başlar; bu dönem hem `009-putlarmekke` (Amr b. Luhay) hem de `004-kusay` (Huleyl b. Hubeşiyye ve Kureyş'in iktidarı) olaylarının siyasî zeminini oluşturur [T-010-curhum-05, T-010-curhum-07, T-010-curhum-12]. (2) **Zemzem kuyusunun kaybolması ve Kâbe eşyalarının gömülmesi**, yüzyıllar sonra Abdülmuttalib'in kuyuyu yeniden açıp (`007-zemzem`) Hâşimoğullarının Mekke'deki manevî ve siyasî ağırlığını kuracağı anlatının ilk halkasıdır [T-010-curhum-07, T-010-curhum-08, T-010-curhum-13]. (3) Erken İslam tarihçiliğinde **"Mekke zulmü barındırmaz"** (`en-Nâsse` / `Bekke`) ilkesinin en güçlü tarihsel örneği Cürhüm'ün düşüşü üzerinden kurulur [T-010-curhum-07, T-010-curhum-11, T-010-curhum-15].

### Kenar Notları

> **Kenar Notu 1 (`en-Nâsse`, `Bekke` ve `el-Bâsse` Adları):** İbn Hişâm `1/114` (İbn İshâk) ve Taberî `2/284`, Mekke'nin zulüm yapanı mutlaka dışarı attığı için **`en-Nâsse`** (süren) ve zorbaların boynunu kırdığı (`تبك أعناق الجبابرة`) için **`Bekke`** diye anıldığını aktarır (Ezrakî `1/88–89` aynı anlamda **`el-Bâsse`** lafzını ve Abdullah b. Amr b. el-Âs rivayetini kaydeder) [T-010-curhum-07, T-010-curhum-11, T-010-curhum-15]. İbn Hişâm `1/114` ise dilbilimci **Ebû Ubeyde**'den farklı bir açıklama ekleyerek *Bekke*'nin Kâbe ve mescit çevresindeki yoğun kalabalık ve izdihamdan (`يتباكون` — su başına yığılan develer gibi, Âmân b. Ka'b et-Temîmî beytiyle) türediğini belirtir [T-010-curhum-07].

> **Kenar Notu 2 (Füheyre ve Kam'a Soylarının Birleştirilmemesi):** Kaynaklar Amr b. Luhay'ın Cürhümlü anne soyunu dört farklı biçimde verir: (a) *Esnâm* `1/8`: **Füheyre bint Amr b. el-Hâris** veya **Kam'a bint Mudâd el-Cürhümî** (yönetici: el-Hâris) [T-010-curhum-09]; (b) *Feth* `6/548` (İbnü'l-Kelbî'den): **Füheyre bint Amr b. el-Hâris b. Mudâd el-Cürhümî** [T-010-curhum-05]; (c) *Taberî* `2/284`: **Füheyre bint Âmir b. el-Hâris b. Mudâd** [T-010-curhum-15]; (d) *Ezrakî* `1/100`: **Füheyre bint Âmir b. Amr b. el-Hâris b. Mudâd b. Amr** (Luhay Mekke'yi aldıktan sonra evlenir) [T-010-curhum-12]. Bu şecereler tek bir bileşik soyda eritilmemiştir.

> **Kenar Notu 3 (Ezrakî `1/96` Metin İçi Gerilimi):** Ezrakî `1/95`'te Mekke yönetimini ilk alanın **Rebîa b. Hârise (= Luhay)** olduğunu, `1/100`'de ise Luhay'ın Füheyre ile sonradan evlenip **Amr b. Luhay**'ın dünyaya geldiğini açıkça yazar [T-010-curhum-12]. Buna karşılık aradaki `1/96` sayfasında Harem'e yaklaşan Cürhümlünün kanının helal ilan edilmesini aktarırken metin **`فقال عمرو بن لحي - وهو ربيعة بن حارثة بن عمرو بن عامر`** (oğul Amr ile baba Rebîa/Luhay'ı birleştiren bir ibare) kullanır [T-010-curhum-12]. Bu tutarsızlık metnin kendi iç kaymasıdır; olay sırasını değiştirmez.

> **Kenar Notu 4 (Ecyâd ve Kuaykıân Etimoloji Tartışması):** İbn Hişâm `1/112` Kuaykıân'ı Mudâd ordusunun silah şıkırtısına (`يقعقع`), Ecyâd'ı ise es-Sümeyda'nın safkan atlarına (`جياد الخيل`) bağlar [T-010-curhum-07]. Şârih Süheylî `2/16–17` buna dilbilimsel itiraz getirerek `ciyâd` (atlar) kelimesinin çoğulunun `ecyâd` olamayacağını, `ecyâd`'ın **`cîd` (boyun)** kelimesinin çoğulu olup Mudâd'ın orada yüz Amâlikalının boynunu vurmasından geldiğini aktarır; Kuaykıân'ı da bazı Mekke tarihçilerinin Tübba'nın silah yığmasına bağladığını ekler [T-010-curhum-19].

> **Kenar Notu 5 (Kâbe İçi Kuyu ve 500 Yıllık Yılan):** Ezrakî `1/87–88` ve Süheylî `2/17`, Cürhüm'ün hırsızlık girişimi üzerine Kâbe içindeki hediye kuyusunu beş yüz yıl koruyan yılanı anlatır; Kureyş Kâbe'yi yeniden inşa edeceği sırada bir kuş bu yılanı alıp Ecyâd'a götürür (Taberî `2/287` de İbn İshâk'tan Kureyş dönemindeki yılan ve kuş sahnesini nakleder) [T-010-curhum-11, T-010-curhum-15, T-010-curhum-19]. G. R. Hawting (1980/2019) bu Kâbe içi kuru kuyuyu (*bi'ru'l-Kâbe* / *cübb*) Zemzem anlatılarının dönüşümünde kilit unsur sayar; Uri Rubin (1986) ise bu çukurun gerçek bir adak hazinesi (*hızâne*) olduğunu savunur [T-010-curhum-24, T-010-curhum-25].

---

## Modül V — Kur'an Bağlantısı ve 60 Nüzul Sıralaması Bandı

**Kur'an-ı Kerim'de Cürhüm kabilesinin adı veya Mekke'den çıkarılış olayı geçmez.** Aşağıdaki üç âyet, olayın tarihsel kanıtı değil; klasik tarih ve hadis geleneğinin Harem'in dokunulmazlığı (`22:25`), Hz. İsmâil'in Mekke vadisine yerleştirilmesi (`14:37`) ve Kâbe'nin güven ile temizlik ahdi (`2:125`) çerçevesinde kurduğu **arka plan** bağlantılarıdır.

### 5.1. Nüzul Sıralaması Verisi (`sure_matrisi.json` — Soy Esaslı)

| Metrik | Sure 22 (Hac) — `arka plan` | Sure 14 (İbrâhîm) — `arka plan` | Sure 2 (Bakara) — `arka plan` |
|---|---|---|---|
| **Ayet Sayısı** | 78 ayet | 52 ayet | 286 ayet |
| **Mekkî / Medenî Soy** | **2 Mekkî · 1 Medenî** (`yuksek_tartismali: true`) | **4 Mekkî · 0 Medenî** (`donem_uyusmazligi: false`) | **0 Mekkî · 4 Medenî** (`donem_uyusmazligi: false`) |
| **Mısır Nüzul Sırası** | 103. (Medenî) | 72. (Mekkî) | 87. (Medenî) |
| **Medyan Sıra** | 94.5 | 70 | 86 |
| **En Erken – En Geç Sıra** | 2. – 109. (yayılım: 107) | 2. – 83. (yayılım: 81) | 1. – 94. (yayılım: 93) |
| **Nöldeke Dönemi** | Medenî (`medeni`) | Geç Mekkî (`gec_mekki`) | Medenî (`medeni`) |
| **Tanık ve İlişki** | [T-010-curhum-01] — Harem'de yerli-yolcu eşitliği ve zulümle ilhad yasağı | [T-010-curhum-02] — İsmâil'in Mekke vadisine yerleştirilmesi | [T-010-curhum-03] — Kâbe'nin güven yeri ve temizlenmesi ahdi |

### 5.2. Doğrulanmış Arapça Tam Metinler (Usmânî Mushaf) ve Birebir Mealler

**1. Hac 22:25 (Arka Plan — Mescid-i Harâm'da Yerli-Yolcu Eşitliği ve Zulümle İlhad Yasağı)** [T-010-curhum-01]
> إِنَّ ٱلَّذِينَ كَفَرُوا۟ وَيَصُدُّونَ عَن سَبِيلِ ٱللَّهِ وَٱلْمَسْجِدِ ٱلْحَرَامِ ٱلَّذِى جَعَلْنَٰهُ لِلنَّاسِ سَوَآءً ٱلْعَٰكِفُ فِيهِ وَٱلْبَادِ ۚ وَمَن يُرِدْ فِيهِ بِإِلْحَادٍۭ بِظُلْمٍۢ نُّذِقْهُ مِنْ عَذَابٍ أَلِيمٍۢ

- **Diyanet İşleri Başkanlığı Meali (`tr.diyanet`, birebir):** Doğrusu inkar edenleri, Allah'ın yolundan, yerli ve yolcu bütün insanlar için eşit kılınan Mescidi Haram'dan alıkoyanları ve orada zulm ile yanlış yola saptırmak isteyeni, can yakıcı bir azaba uğratırız.
- **Sahih International (`en.sahih`, birebir):** Indeed, those who have disbelieved and avert [people] from the way of Allah and [from] al-Masjid al-Haram, which We made for the people - equal are the resident therein and one from outside; and [also] whoever intends [a deed] therein of deviation [in religion] or wrongdoing - We will make him taste of a painful punishment.

**2. İbrâhîm 14:37 (Arka Plan — Ekinsiz Mekke Vadisi)** [T-010-curhum-02]
> رَّبَّنَآ إِنِّىٓ أَسْكَنتُ مِن ذُرِّيَّتِى بِوَادٍ غَيْرِ ذِى زَرْعٍ عِندَ بَيْتِكَ ٱلْمُحَرَّمِ رَبَّنَا لِيُقِيمُوا۟ ٱلصَّلَوٰةَ فَٱجْعَلْ أَفْـِٔدَةًۭ مِّنَ ٱلنَّاسِ تَهْوِىٓ إِلَيْهِمْ وَٱرْزُقْهُم مِّنَ ٱلثَّمَرَٰتِ لَعَلَّهُمْ يَشْكُرُونَ

- **Diyanet İşleri Başkanlığı Meali (`tr.diyanet`, birebir):** "Rabbimiz! Ben çocuklarımdan kimini, namaz kılabilmeleri için Senin kutsal evinin yanında, ziraata elverişsiz bir vadiye yerleştirdim. Rabbimiz! İnsanların gönüllerini onlara meylettir, şükretmeleri için onları ürünlerle rızıklandır."
- **Sahih International (`en.sahih`, birebir):** Our Lord, I have settled some of my descendants in an uncultivated valley near Your sacred House, our Lord, that they may establish prayer. So make hearts among the people incline toward them and provide for them from the fruits that they might be grateful.

**3. Bakara 2:125 (Arka Plan — Kâbe'nin Güven Yeri ve Temizlik Ahdi)** [T-010-curhum-03]
> وَإِذْ جَعَلْنَا ٱلْبَيْتَ مَثَابَةًۭ لِّلنَّاسِ وَأَمْنًۭا وَٱتَّخِذُوا۟ مِن مَّقَامِ إِبْرَٰهِۦمَ مُصَلًّۭى ۖ وَعَهِدْنَآ إِلَىٰٓ إِبْرَٰهِۦمَ وَإِسْمَٰعِيلَ أَن طَهِّرَا بَيْتِىَ لِلطَّآئِفِينَ وَٱلْعَٰكِفِينَ وَٱلرُّكَّعِ ٱلسُّجُودِ

- **Diyanet İşleri Başkanlığı Meali (`tr.diyanet`, birebir):** Kabeyi, insanlar için toplanma ve güven yeri kılmıştık. İbrahim'in makamını namaz yeri edinin, dedik. Evimi ziyaret edenler, kendini ibadete verenler, rüku ve secde edenler için temiz tutun diye İbrahim ve İsmail'e ahd verdik.
- **Sahih International (`en.sahih`, birebir):** And [mention] when We made the House a place of return for the people and [a place of] security. And take, [O believers], from the standing place of Abraham a place of prayer. And We charged Abraham and Ishmael, [saying], "Purify My House for those who perform Tawaf and those who are staying [there] for worship and those who bow and prostrate [in prayer]."

### 5.3. Klasik Tefsir Çerçevesi (`Hac 22:25`) — Ayrı Hükümler

Okunan üç klasik tefsirin hiçbiri `Hac 22:25` âyetinin nüzul bağlamını Cürhüm'e bağlamaz; her birinin verdiği hüküm ayrıdır:
- **Taberî (*Câmiu'l-beyân*, 22:25):** Kâfirlerin müminleri Mescid-i Harâm'dan engellemesini, yerleşik (`el-âkif`) ile dışarıdan gelenin (`el-bâd`) hürmet ve konaklama eşitliğini açıklar; Hz. Ömer'in hacılara Mekke evlerinin kapılarını açık tutturduğuna dair İbn Sâbit rivayetini, ayrıca İbn Abbâs, Mücâhid, Katâde ve Saîd b. Cübeyr görüşlerini aktarır [T-010-curhum-20].
- **İbn Kesîr (*Tefsîru'l-Kur'âni'l-Azîm*, 22:25):** Âyetin **Medenî** olduğuna delil getirir (`وفي هذه الآية دليل على أنها مدنية`), Mescid-i Harâm'dan alıkoyma bağlamını Bakara 2:217 ile karşılaştırır ve Mekke evlerinin mülkiyeti ile kiralanması üzerine Şâfiî–İshâk b. Râhûye tartışmasını aktarır [T-010-curhum-21].
- **Kurtubî (*el-Câmi' li-ahkâmi'l-Kur'ân*, 22:25):** İlk meselede âyeti **Hudeybiye yılında** Arap müşriklerinin Hz. Peygamber'i Mescid-i Harâm'dan alıkoyması bağlamına bağlar (`حين صدوا رسول الله صلى الله عليه وسلم عن المسجد الحرام عام الحديبية`) ve Mekke'nin fethi (sulh/anve) üzerinden Mekke evlerinin hukukî statüsünü tartışır [T-010-curhum-22].

---

## Modül VI — Klasik Hadis, Siyer, Tarih ve Tefsir Metinleri

### 6.1. Hadis ve Şerh Kaynakları

1. **Sahîh-i Buhârî, no. 3364 (`Abdürrezzâk ← Ma'mer ← Eyyûb & Kesîr b. Kesîr ← Saîd b. Cübeyr ← İbn Abbâs` — yerleşme ve su şartı)** [T-010-curhum-04]:
   > «حَتَّى مَرَّتْ بِهِمْ رُفْقَةٌ مِنْ جُرْهُمَ ـ أَوْ أَهْلُ بَيْتٍ مِنْ جُرْهُمَ ـ مُقْبِلِينَ مِنْ طَرِيقِ كَدَاءٍ فَنَزَلُوا فِي أَسْفَلِ مَكَّةَ [...] فَقَالُوا أَتَأْذَنِينَ لَنَا أَنْ نَنْزِلَ عِنْدَكِ فَقَالَتْ نَعَمْ، وَلَكِنْ لاَ حَقَّ لَكُمْ فِي الْمَاءِ. قَالُوا نَعَمْ.»
   *"Nihayet Kedâ yolundan gelen bir Cürhüm topluluğu —veya Cürhüm'den bir ev halkı— Mekke'nin aşağısına konakladı [...] 'Yanına yerleşmemize izin verir misin?' dediler. Hâcer 'Evet, fakat suda hakkınız yoktur' dedi. 'Peki' dediler."*

2. **İbn Hacer, *Fethu'l-bârî*, c. 6, s. 548 (İbnü'l-Kelbî aktarımı — akrabalık, savaşlar ve 300 yıl)** [T-010-curhum-05]:
   > «وذكر بن الكلبي أن سبب قيام عمرو بن لحي بأمر الكعبة ومكة أن أمه فهيرة بنت عمرو بن الحارث بن مضاض الجرهمي وكان أبوها آخر من ولي أمر مكة من جرهم فقام بأمر البيت سبطه عمرو بن لحي فصار ذلك في خزاعة بعد جرهم ووقع بينهم في ذلك حروب إلى أن انجلت جرهم عن مكة ثم تولت خزاعة أمر البيت ثلاثمائة سنة إلى أن كان آخرهم يدعى أبا غبشان...»
   *"İbnü'l-Kelbî zikretti ki Amr b. Luhay'ın Kâbe ve Mekke işini üstlenmesinin sebebi, annesinin Cürhümlü Füheyre bint Amr b. el-Hâris b. Mudâd olmasıydı; babası Cürhüm'den Mekke işini yöneten son kişiydi. Beyt'in işini onun torunu Amr b. Luhay üstlendi; böylece yönetim Cürhüm'den sonra Huzâa'ya geçti. Bu uğurda aralarında Cürhüm Mekke'den sürülünceye kadar savaşlar çıktı; sonra Huzâa Beyt'in işini sonuncuları Ebû Gubşân diye anılan kişiye dek üç yüz yıl yönetti..."*

3. **Abdürrezzâk, *el-Musannef*, c. 5, s. 315, no. 9718 (`Ma'mer ← Zührî` — kazıda yalnız kılıçlar, `007` T07)** [T-010-curhum-06]:
   > «ثم حفر حتى أدرك سيوفا دفنت في زمزم، فلما رأت قريش أنه قد أدرك السيوف فقالوا لعبد المطلب: أحذنا مما وجدت، فقال عبد المطلب: بل هذه السيوف لبيت الله»
   *"Sonra kazdı, ta ki Zemzem'e gömülmüş kılıçlara ulaştı. Kureyş onun kılıçlara ulaştığını görünce 'Ey Abdülmuttalib, bulduğundan bize de pay ver' dedi. Abdülmuttalib 'Hayır, bu kılıçlar Allah'ın evinindir' dedi."*

### 6.2. Siyer ve Tarih Kaynakları (OpenITI Sayfa Sonlarına Göre)

1. **İbn Hişâm, *es-Sîretü'n-Nebeviyye*, c. 1, s. 113–117 (`Ziyâd el-Bekkâî ← İbn İshâk`)** [T-010-curhum-07]:
   - *Savaş (`1/113–114`):*
     > «ثم إن جرهما بغوا بمكة، واستحلوا خلالا من الحرمة، فظلموا من دخلها من غير أهلها، وأكلوا مال الكعبة الذي يهدى لها، فرق أمرهم. فلما رأت بنو بكر بن عبد مناة بن كنانة، وغبشان من خزاعة ذلك، أجمعوا لحربهم وإخراجهم من مكة. فآذنوهم بالحرب فاقتتلوا، فغلبتهم بنو بكر وغبشان فنفوهم من مكة.»
   - *Gömü (`1/114`, altın sıfatı yok):*
     > «فخرج عمرو بن الحارث بن مضاض الجرهمي بغزالي الكعبة وبحجر الركن، فدفنها في زمزم، وانطلق هو ومن معه من جرهم إلى اليمن»
   - *Birinci mersiye (`1/114–115`, araya giren cevaba giriş beytiyle birlikte):*
     > «وقائلة والدمع سكب مبادر ... وقد شرقت بالدمع منها المحاجر / كأن لم يكن بين الحجون إلى الصفا ... أنيس ولم يسمر بمكة سامر / فقلت لها والقلب مني كأنما ... يلجلجه بين الجناحين طائر / بلى نحن كنا أهلها فأزالنا ... صروف الليالي والجدود العواثر [...] قال ابن هشام: قوله «فأبناؤه منا»، عن غير ابن إسحاق.»
   - *İkinci şiir ve Yemen taşı notu (`1/116`, şair adı verilmez):*
     > «وقال عمرو بن الحارث أيضا يذكر بكرا وغبشان، وساكني مكة الذين خلفوا فيها بعدهم: يا أيها الناس سيروا إن قصركم ... أن تصبحوا ذات يوم لا تسيرونا / حثوا المطي وأرخوا من أزمتها ... قبل الممات وقضوا ما تقضونا / كنا أناسا كما كنتم فغيرنا ... دهر فأنتم كما كنا تكونونا [...] وحدثني بعض أهل العلم بالشعر: أن هذه الأبيات أول شعر قيل في العرب، وأنها وجدت مكتوبة في حجر باليمن، ولم يسم لي قائلها.»
   - *Yalnız Gubşân yönetimi ve dağınık Kureyş (`1/117`):*
     > «ثم إن غبشان من خزاعة وليت البيت دون بني بكر بن عبد مناة، وكان الذي يليه منهم عمرو بن الحارث الغبشاني، وقريش إذ ذاك حلول وصرم، وبيوتات متفرقون في قومهم من بني كنانة، فوليت خزاعة البيت يتوارثون ذلك كابرا عن كابر، حتى كان آخرهم حليل بن حبشية بن سلول بن كعب بن عمرو الخزاعي.»

2. **İbn Hişâm, *es-Sîretü'n-Nebeviyye*, c. 1, s. 146 (adsız anlatıcı — Abdülmuttalib kazısı, `007` T04)** [T-010-curhum-08]:
   > «فلما تمادى به الحفر وجد فيها غزالين من ذهب، وهما الغزالان اللذان دفنت جرهم فيها حين خرجت من مكة، ووجد فيها أسيافا قلعية وأدراعا»
   *"Kazıyı sürdürünce orada iki altın ceylan —ki Cürhüm Mekke'den çıkarken oraya gömdüğü iki ceylandır— ile Kal'î kılıçlar ve zırhlar buldu."*

3. **İbnü'l-Kelbî, *Kitâbü'l-Esnâm*, c. 1, s. 8 (Amr b. Luhay ve savaş) ve s. 9 (İsâf–Nâile — ayrı zincir)** [T-010-curhum-09, T-010-curhum-10]:
   - *s. 8 (`T-010-curhum-09`):*
     > «وكانت أم عمرو بن لحي فهيرة بنت عمرو بن الحارث. ويقال قمعة بنت مضاض الجرهمي. وكان الحارث هو الذي يلي أمر الكعبة. فلما بلغ عمرو بن لحي نازعه في الولاية وقاتل جرهما ببني إسماعيل. فظفر بهم وأجلاهم عن الكعبة. ونفاهم من بلاد مكة وتولى حجابة البيت بعدهم.»
   - *s. 9 (`T-010-curhum-10` — ayrı zincir: `الكلبي عن أبي صالح عن ابن عباس`):*
     > «قال أبو المنذر هشام بن محمد فحدث الكلبي عن أبي صالح عن ابن عباس أن إسافا ونائلة رجل من جرهم يقال له إساف بن يعلى ونائلة بنت زيد من جرهم وكان يتعشقها في أرض اليمن فأقبلوا حجاجا فدخلا الكعبة فوجدا غفلة من الناس وخلوة في البيت ففجر بها في البيت فمسخا»

4. **Ezrakî, *Ahbâru Mekke*, c. 1, s. 80 (Hz. Ömer), s. 92–100 (Kelbî ← Ebû Sâlih) ve c. 2, s. 41 (adsız ikinci gömü haberi)** [T-010-curhum-11, T-010-curhum-12, T-010-curhum-13]:
   - *1/92 (birinci gömü haberi — Mudâd b. Amr, seller yok):*
     > «فلما رأى مضاض بن عمرو بن الحارث بن مضاض ما تعمل جرهم في الحرم، وما تسرق من مال الكعبة سرا وعلانية، عمد إلى غزالين كانا في الكعبة من ذهب، وأسياف قلعية، فدفنها في موضع بئر زمزم، وكان ماء زمزم قد نضب وذهب لما أحدثت جرهم في الحرم ما أحدثت، حتى غبي مكان البير ودرس، فقام مضاض بن عمرو وبعض ولده في ليلة مظلمة، فحفر في موضع بئر زمزم وأعمق، ثم دفن فيه الأسياف والغزالين»
   - *1/95 ve 1/100 (Luhay'ın ilk yönetimi, sonra Füheyre ile evlilik ve Amr'ın doğumu, 500 yıl):*
     > «وانخزعت خزاعة بمكة، فأقام بها ربيعة بن حارثة بن عمرو بن عامر، وهو لحي، فولي أمر مكة، وحجابة الكعبة. [...] فتزوج لحي وهو ربيعة بن حارثة بن عمرو بن عامر - فهيرة بنت عامر بن عمرو بن الحارث بن مضاض بن عمرو الجرهمي ملك جرهم، فولدت له عمرا، وهو عمرو بن لحي [...] قال: فكان عمرو بن لحي يلي البيت وولده من بعده خمسمائة سنة، حتى كان آخرهم حليل بن حبشية»
   - *2/41 (ikinci gömü haberi — `"وقال بعض أهل العلم"`, seller ve Amr b. el-Hâris):*
     > «وقال بعض أهل العلم: كانت جرهم تشرب من ماء زمزم [...] نضب ماء زمزم، وانقطع فلم يزل موضعه يدرس ويتقادم وتمر عليه السيول عصرا بعد عصر حتى غبي مكانه، وقد كان عمرو بن الحارث بن مضاض بن عمرو الجرهمي قد وعظ جرهم [...] عمد إلى غزالين كانا في الكعبة من ذهب وأسياف قلعية، كانت أيضا في الكعبة فحفر لذلك كله بليل في موضع زمزم ودفنه سرا منهم حين خافهم عليه»

5. **Taberî, *Târîhu'r-Rusül ve'l-Mülûk*, c. 2, s. 283–286 (`فيما حدثت عن هشام بن محمد، عن أبيه`)** [T-010-curhum-15]:
   - *Âfet, savaş, gömü ve sel (`2/284–285`):*
     > «فبعث الله على جرهم الرعاف والنمل، فأفناهم فاجتمعت خزاعة ليجلوا من بقي، ورئيسهم عمرو بن ربيعة بن حارثة، وأمه فهيرة بنت عامر بن الحارث ابن مضاض، فاقتتلوا فلما أحس عامر بن الحارث بالهزيمة، خرج بغزالي الكعبة وحجر الركن يلتمس التوبة [...] فلم تقبل توبته، فألقى غزالي الكعبة وحجر الركن في زمزم، ثم دفنها وخرج من بقي من جرهم إلى أرض من أرض جهينة، فجاءهم سيل أتي فذهب بهم، فذلك قول أمية بن أبي الصلت: وجرهم دمنوا تهامة في الدهر / فسالت بجمعهم إضم»
   - *Benî Kusay itirazı, Gubşânî'nin iki şiir parçası ve Âmir'in `فأبادنا` lafzı (`2/285`):*
     > «وولي البيت عمرو بن ربيعة وقال بنو قصي: بل وليه عمرو بن الحارث الغبشاني، وهو يقول: ونحن ولينا البيت من بعد جرهم / لنعمره من كل باغ وملحد [...] وقال: واد حرام طيره ووحشه / نحن ولاته فلا نغشه [...] وقال عامر بن الحارث: كأن لم يكن بين الحجون إلى الصفا / أنيس ولم يسمر بمكة سامر // بلى نحن كنا أهلها فأبادنا / صروف الليالى والجدود العواثر»

6. **Ya'kūbî (`1/222`) ve Mes'ûdî (`1/189`) (geç dönem karşıt derlemeler)** [T-010-curhum-17, T-010-curhum-18]:
   - *Ya'kūbî `1/222`:* «وطغت جرهم، وبغت، وظلمت، وفسقت في الحرم، فسلط الله عليهم الذر، فأهلكوا به عن آخرهم [...] ولم يكن أحد يقوم بأمر الكعبة في أيام جرهم غير ولد إسماعيل»
   - *Mes'ûdî `1/189`:* «فبعث الله على جرهم الرعاف والنمل وغير ذلك من الآفات فهلك كثير منهم، وكثر ولد إسماعيل وصاروا ذوي قوة ومنعة فغلبوا على أخوالهم جرهم وأخرجوهم من مكة»

---

## Modül VII — Aktarım Çizgileri, Ortak Düğümler ve Parça Bazlı Kanıt Sınırları

Cürhüm'ün Mekke'den çıkarılması için **dört bağımsız erken tanık yoktur**; bu nedenle bağımsız kol sayısı verilmez. Aşağıdaki inceleme, metinleri taşıdıkları **haber parçalarına** göre ayırır ve özellikle Taberî, Ezrakî (`1/90–100`) ve *Kitâbü'l-Esnâm*'ın açık isnadlarındaki ortak düğümü — **Muhammed b. es-Sâib el-Kelbî**'yi — gösterir. *Fethu'l-bârî* yalnız İbnü'l-Kelbî'ye atıf yapar, babasını anmaz; bu yüzden ayrı tutulur.

### 7.1. Parça Bazlı Aktarım Tablosu

| Haber Parçası | Aktarım Çizgisi ve Senet | Ortak Düğüm / Bağımsızlık Sınırı | Kaynak & Tanık |
|---|---|---|---|
| **1. Yerleşme ve su şartı** *(çıkarılma yok)* | `Abdürrezzâk ← Ma'mer ← Eyyûb & Kesîr b. Kesîr ← Saîd b. Cübeyr ← İbn Abbâs` (ve `Ezrakî 2/39–41`: `İbn Cüreyc ← Kesîr ← Saîd ← İbn Abbâs`) | Çıkarılma savaşını anlatmaz; yalnız Kedâ yolundan geliş, Hâcer'in su şartı ve İsmâil'in evliliğine tanıklık eder. | *Buhârî* 3364 [T-010-curhum-04] |
| **2. Tasm ve Cürhüm uyarısı** *(savaş ayrıntısı yok)* | `Mehdî ← Abdullah b. Muâz ← Ma'mer ← Katâde ← Ömer b. el-Hattâb` | Yalnız Harem'i hafife alma yüzünden Cürhüm'ün helakini anar; savaş ve gömü ayrıntısı vermez. | *Ezrakî* 1/80 [T-010-curhum-11] |
| **3. İbn İshâk / Medine Siyer Çizgisi** *(Katûrâ, savaş, gömü, şiir, Gubşân)* | `Ziyâd el-Bekkâî ← İbn İshâk` (`İbn Hişâm 1/110–118`); ayrıca ilk yerleşme için `Osman b. Sâc ← İbn İshâk` (`Ezrakî 1/81–84`) | Benî Bekr + Gubşân savaşı, yalnız Gubşân yönetimi (el-Gubşânî), iki ceylan + köşe taşı gömüsü, Yemen'e göç. Kelbî havzasından belirgin biçimde ayrılır. | *İbn Hişâm* 1/110–118 [T-010-curhum-07] |
| **4. Kelbî Ailesi Havzası (3 metinde açık isnad, 1 metinde yalnız atıf)** | (a) `Ezrakî 1/90–100`: `dedesi ← Saîd b. Sâlim ← Osman b. Sâc ← el-Kelbî ← Ebû Sâlih`<br/>(b) `Esnâm 1/8`: `Hişâm İbnü'l-Kelbî ← babası ve diğerleri`<br/>(c) `Feth 6/548`: İbn Hacer, `وذكر بن الكلبي` diyerek İbnü'l-Kelbî'ye atıf yapar; babası burada anılmaz<br/>(d) `Taberî 2/283–286`: `adı verilmeyen aracı («فيما حدثت عن») ← Hişâm ← babası` | **Bağımsız dört kol değildir.** (a), (b) ve (d) isnadlarında ortak ad Muhammed b. es-Sâib el-Kelbî'dir; *Esnâm*'da yanında adı verilmeyen «diğerleri» de vardır. *Feth*'te bağ yalnız İbnü'l-Kelbî'ye atıftır; aile yakınlığı babaya uzanan bir isnad yerine geçmez. Taberî'deki önceki `İbn Humeyd ← Seleme ← İbn İshâk` yolu Kâbe inşasına aittir, Cürhüm/hazine pasajı yeni başlangıçla Hişâm'dan alınır; Ümeyye b. Ebi's-Salt beyti aynı anlatının içindedir. Aynı havza içinde bile Ezd göçü (Ezrakî), İsmâiloğulları desteği (*Esnâm*), âfet/sel (Taberî) ve gömü unsurları kendi aralarında ayrışır. | *Ezrakî* 1/90–100 [T-010-curhum-12]; *Esnâm* 1/8 [T-010-curhum-09]; *Feth* 6/548 [T-010-curhum-05]; *Taberî* 2/283–286 [T-010-curhum-15] |
| **5. İsâf ve Nâile (ayrı zincir)** | (a) `Esnâm 1/9`: `Hişâm ← el-Kelbî ← Ebû Sâlih ← İbn Abbâs`<br/>(b) `Ezrakî 1/88`: adsız ilim ehli & İbn Ebi'z-Zinâd | `Esnâm 1/9` zinciri yalnız İsâf–Nâile haberine aittir, önceki `1/8` savaşına taşınmaz. | *Esnâm* 1/9 [T-010-curhum-10]; *Ezrakî* 1/88 [T-010-curhum-11] |
| **6. Adsız ikinci gömü haberi** | `Ezrakî 2/41`: `«وقال بعض أهل العلم»` (adı verilmeyen ilim ehli) | Senetsizdir; seller ve Amr b. el-Hâris'in iki altın ceylan + Kal'î kılıçları gömmesiyle `Ezrakî 1/92`'den ayrılır. | *Ezrakî* 2/41 [T-010-curhum-13] |
| **7. Abdülmuttalib kazısı (çapraz tanıklar)** | (a) `İbn Hişâm 1/145–147` (adsız anlatıcı: altın ceylanlar, Kal'î kılıçlar, zırhlar)<br/>(b) `Abdürrezzâk 5/315` & `Ezrakî 2/43` (`Ma'mer ← Zührî`: yalnız kılıçlar)<br/>(c) `Ezrakî 2/46–47` (Ali girişli İbn İshâk) | Olayın değil, yüzyıllar sonraki kazının rivayetleridir; gömü listeleriyle tam çakışmaz. | [T-010-curhum-06, T-010-curhum-08, T-010-curhum-14] |
| **8. Geç dönem derleme ve şerhler** | `İbn Sa'd` (1/43, 54), `Ya'kūbî` (1/222), `Mes'ûdî` (1/187–189, 219), `Süheylî` (2/7–19) | Bağımsız erken kol sayılmaz; nesep, kral süreleri, İsmâiloğulları/İyâd varyantları ve etimoloji tartışmaları için kullanılır. | [T-010-curhum-16, T-010-curhum-17, T-010-curhum-18, T-010-curhum-19] |

### 7.2. Parça Bazlı Aktarım ve Ortak Düğüm Şeması

```mermaid
flowchart TD
    subgraph P1["Parça 1: Yerleşme (çıkarılma yok)"]
        B3364["Buhârî 3364<br/>Ma'mer ← Eyyûb & Kesîr ← Saîd ← İbn Abbâs"]
    end

    subgraph P2["Parça 2: Çıkarılma Savaşı ve Yönetim"]
        IH["İbn İshâk ← Ziyâd el-Bekkâî<br/>(İbn Hişâm 1/111–117)<br/>Benî Bekr + Gubşân | el-Gubşânî"]
        KELBI["Üç açık isnadda ortak ad:<br/>Muhammed b. es-Sâib el-Kelbî"]
        KELBI -->|"Osman b. Sâc ← el-Kelbî ← Ebû Sâlih"| EZ1["Ezrakî 1/90–100<br/>Me'rib/Ezd, Luhay, Mudâd gömüsü"]
        KELBI -->|"Hişâm İbnü'l-Kelbî"| ESN["Kitâbü'l-Esnâm 1/8<br/>Amr b. Luhay + İsmâiloğulları"]
        IBNK["İbnü'l-Kelbî'ye atıf<br/>(babası bu yerde anılmıyor)"] -.->|"وذكر بن الكلبي"| FETH["Fethu'l-bârî 6/548<br/>Savaşlar + 300 yıl (İsmâiloğulları yok)"]
        KELBI -->|"Adı verilmeyen aracı ← Hişâm ← babası"| TAB["Taberî 2/283–286<br/>Âfet + Amr b. Rebîa + Ümeyye beyti"]
    end

    subgraph P3["Parça 3: İsâf–Nâile (ayrı zincir)"]
        ESN9["Esnâm 1/9<br/>Hişâm ← el-Kelbî ← Ebû Sâlih ← İbn Abbâs"]
        EZ88["Ezrakî 1/88<br/>Adsız ilim ehli & İbn Ebi'z-Zinâd"]
    end

    subgraph P4["Parça 4: Zemzem Gömüsü ve Sonraki Kazı"]
        IH114["İbn Hişâm 1/114 & Taberî 2/284–285<br/>2 ceylan + köşe taşı (altın sıfatı yok)"]
        EZ92["Ezrakî 1/92 (Kelbî)<br/>Mudâd: 2 altın ceylan + Kal'î kılıç"]
        EZ241["Ezrakî 2/41 (adsız: 'bazı ilim ehli')<br/>Seller + Amr: 2 altın ceylan + Kal'î kılıç"]
        KAZI["Kazı (007-zemzem):<br/>İbn Hişâm 1/146 (ceylan+kılıç+zırh)<br/>Zührî / Abdürrezzâk 5/315 (yalnız kılıç)"]
    end
```

---

## Modül VIII — Çağdaş Epigrafi, Arkeoloji ve Eski Metinler (Motif Arka Planı)

### 8.1. Epigrafi ve Arkeoloji Sınırı

- **Epigrafik tarama sınırı:** **Bu çalışmanın açık kaynak taramasında Cürhüm kabilesini, Mudâd veya Amr b. el-Hâris'i ya da Mekke'deki Cürhüm–Huzâa çatışmasını doğrudan anan çağdaş bir taş yazıtı bulunamadı.** Taramanın sonuçsuz kalması böyle bir yazıtın kesinlikle hiç var olmadığını kanıtlamaz; yalnızca mevcut açık kaynak verileriyle olaya dair çağdaş epigrafik doğrulama yapılamadığını gösterir.
- **Arkeolojik sınır:** Kâbe ve Zemzem çevresi kesintisiz ibadet alanı olduğundan, Cürhüm dönemine ya da Zemzem'in kapatıldığı katmana dair modern bir arkeolojik kazı raporu bu çalışmada okunmamıştır.

### 8.2. Eski Metinler — Yalnız Motif Arka Planı

Modern araştırmacılar (G. R. Hawting 1980/2019 ve Uri Rubin 1986), Cürhüm liderinin Kâbe eşyalarını saklayıp kuyunun yerinin kaybolması anlatısını Yakın Doğu'daki daha eski kutsal mabet eşyası saklama geleneğiyle yapısal olarak karşılaştırırlar [T-010-curhum-24, T-010-curhum-25]. Bu metin Cürhüm anlatısının doğrudan kaynağı olduğu kanıtlanmış bir belge değil, yalnızca akademik karşılaştırmada anılan **motif arka planıdır**:

| Metin | İçerik | Ortak Motif | Temel Fark | Tanık |
|---|---|---|---|---|
| **2. Makkabiler 2:4–8** *(Douay-Rheims çevirisi)* | Peygamber Yeremya, ilahî uyarıyla çadırı, ahit sandığını ve buhur sunağını Musa'nın çıktığı dağdaki oyuk bir mağaraya taşıyıp kapısını kapatır; yerin belirsiz kalacağı bildirilir. | Kutsal mabet eşyalarının kriz/sürgün anında saklanması ve saklandığı yerin gizlenmesi. | Su kuyusu yoktur; eşyalar tarihsel bir kazıyla (Abdülmuttalib gibi) yeniden çıkarılmaz, eskatolojik bir beklentiye bırakılır. | [T-010-curhum-23, T-010-curhum-24, T-010-curhum-25] |

---

## Modül IX — Sinoptik Karşılaştırma ve Akademik Tartışma Analizi

### 9.1. Çıkarılma, Soy, Yönetim, Sürgün ve Şiirler Karşılaştırması

| Boyut | İbn Hişâm (`1/111–117`) [T-010-curhum-07] | Kitâbü'l-Esnâm (`1/8–9`) [T-010-curhum-09, T-010-curhum-10] | Fethu'l-bârî (`6/548`) [T-010-curhum-05] | Ezrakî (`1/90–100`) [T-010-curhum-12] | Taberî (`2/283–286`) [T-010-curhum-15] | Ya'kūbî (`1/222`) & Mes'ûdî (`1/189`) [T-010-curhum-17, T-010-curhum-18] |
|---|---|---|---|---|---|---|
| **Çıkaran Güç / Etken** | **Benî Bekr b. Abdümenât + Gubşân (Huzâa)** | **Amr b. Luhay + İsmâiloğulları** | **Amr b. Luhay / Huzâa** (savaşlar çıkar; İsmâiloğulları desteği geçmez) | **Sa'lebe b. Amr / Ezd** (3 gün savaş; Benî Bekr yok, İsmâiloğulları tarafsız) | Önce **burun kanaması + karınca**, sonra **Amr b. Rebîa (Huzâa)** | Ya'kūbî: yalnız **karınca (`ez-zerr`)**. Mes'ûdî: âfet + **İsmâiloğulları** |
| **Amr b. Luhay'ın Anne Soyu** | Bu fasılda geçmez | **Füheyre bint Amr b. el-Hâris** veya **Kam'a bint Mudâd** (yönetici: el-Hâris) | **Füheyre bint Amr b. el-Hâris b. Mudâd** | **Füheyre bint Âmir b. Amr b. el-Hâris b. Mudâd b. Amr** *(savaştan sonra Luhay ile evlenir)* | **Füheyre bint Âmir b. el-Hâris b. Mudâd** | Anılmaz |
| **Kâbe'yi İlk Devralan** | Yalnız **Gubşân** (**Amr b. el-Hâris el-Gubşânî**; Benî Bekr dışarıda) | **Amr b. Luhay** | **Amr b. Luhay** (300 yıl Huzâa) | **Rebîa b. Hârise (= Luhay)**; sonra Amr b. Luhay ve oğulları (500 yıl) | **Amr b. Rebîa** *(Benî Kusay itirazı: **Amr b. el-Hâris el-Gubşânî**)* | Ya'kūbî: **İsmâiloğulları** hiç bırakmaz. Mes'ûdî: **İyâd b. Nizâr** |
| **Sürgün Yönü / Akıbet** | **Yemen** | Mekke'den sürüldüler | Mekke'den sürüldüler | Savaşta kırıldılar; Mudâd **Kanvenâ ve Haly**'e çekildi (sonra Yemen'e) | **Cüheyne toprağında sel** *(Ümeyye beytinde **İdam**)* | Ya'kūbî: tamamen helak. Mes'ûdî: Cüheyne / **İdam** seli |
| **Ağıt Şairi & Lafzı** | **Amr b. el-Hâris b. Mudâd** (`وليس بمضاض الأكبر`); 16 beyit (`فأزالنا`); 2. şiir 3 beyit | Yok | Yok | **Mudâd b. Amr b. el-Hâris** (Ebû Kubeys bağlamı); 19 beyit (`فأزالنا`); 2. şiir 8 beyit | **Âmir b. el-Hâris**; 2 beyit (`فأبادنا`); 2. şiir 3 beyit *(farklı sıra)* | Mes'ûdî: **el-Hâris b. Mudâd el-Asgar**; 5 beyit (`فأبادنا`) |

### 9.2. Zemzem Gömüsü (`010`) ile Sonraki Kazı Buluntuları (`007`) Karşılaştırması

| Kaynak ve Rol | Önder / Aktör | Zemzem'in Durumu | Gömülen / Çıkarılan Eşya | Köşe Taşı (`حجر الركن`) | Tanık |
|---|---|---|---|---|---|
| **İbn Hişâm `1/111, 114`** *(gömü)* | Amr b. el-Hâris b. Mudâd | Göçerken kapatıldı (`دفنتها`) | İki ceylan *(altın sıfatı yok)* + köşe taşı | **Var** | [T-010-curhum-07] |
| **Taberî `2/284–285`** *(gömü)* | Âmir b. el-Hâris *(tövbe duası sonrası)* | Eşyalar atılıp kuyu kapatıldı (`ثم دفنها`) | İki ceylan *(altın sıfatı yok)* + köşe taşı | **Var** | [T-010-curhum-15] |
| **Ezrakî `1/92`** *(1. gömü — Kelbî)* | Mudâd b. Amr b. el-Hâris *(savaştan önce)* | Zulüm yüzünden önceden kuruyup yeri silindi *(seller yok)* | **İki altın ceylan + Kal'î kılıçlar** | **Yok** | [T-010-curhum-12] |
| **Ezrakî `2/41`** *(2. gömü — adsız)* | Amr b. el-Hâris b. Mudâd *(savaştan önce)* | Su kesildi, **seller** çağlar boyu yeri örttü | **İki altın ceylan + Kal'î kılıçlar** | **Yok** | [T-010-curhum-13] |
| **İbn Hişâm `1/146`** *(kazı — adsız, `007` T04)* | Abdülmuttalib | Kuyu örgüsü ortaya çıkarılır | **İki altın ceylan + Kal'î kılıçlar + zırhlar** | **Yok** | [T-010-curhum-08] |
| **Ezrakî `2/46–47`** *(kazı — Ali girişli, `007` T08)* | Abdülmuttalib | Kuyu örgüsü ortaya çıkarılır | **İki altın ceylan + Kal'î kılıçlar + zırhlar + silahlar** | **Yok** | [T-010-curhum-14] |
| **Abdürrezzâk `5/315` / Ezrakî `2/43`** *(kazı — Zührî, `007` T07)* | Abdülmuttalib | Kazıda önce silahlara, sonra suya ulaşılır | **Yalnız kılıçlar** *(ceylan ve zırh yok)* | **Yok** | [T-010-curhum-06, T-010-curhum-14] |
| **Mes'ûdî `1/219`** *(kazı)* | Abdülmuttalib *(Kubâd dönemi)* | Örgülü kuyu | İki incili altın ceylan + 7 Kal'î kılıç + 7 zırh | **Yok** | [T-010-curhum-18] |

### 9.3. Akademik Tartışma Analizi (Doğrudan Okunan Çalışmalar)

1. **Odak Kayması ve Kutsal Eşya Saklama Motifi (G. R. Hawting 1980 / çev. 2019):** Hawting, Cürhüm'ün Zemzem'i kaybetmesi anlatılarında belirgin bir odak kayması tespit eder: Ezrakî'deki sürümde su önceden kurur ve vurgu eşyaların gizlenmesindedir; İbn Hişâm ve Taberî'de ise eşyalar kuyuya konulup Zemzem'in kendisi kapatılır (s. 157) [T-010-curhum-24]. Hawting, Taberî ve İbn Hişâm'daki `gazâleyi'l-Kâbe` ("Kâbe'nin iki ceylanı") ve `hacerü'r-rükn` (köşe taşı) ifadelerinin alelade hacı adağından öte mabed için temel önem taşıyan nesnelere işaret ettiğini savunur (s. 158–159) [T-010-curhum-24]. Yazar, kutsal eşyaların kriz anında saklanıp yerinin kaybolmasını Yahudi (*2. Makkabiler* 2:4–8) ve Sâmirî (*Sefer ha-Yamim*, *Memar Marqah*) gelenekleriyle karşılaştırır ve erken dönemde Kâbe içi kuru kuyuyla (*bi'ru'l-Kâbe*) bağlantılı bu temanın sonradan Zemzem'e aktarılmış olabileceğini **geçici bir hipotez** olarak önerir (s. 159–170) [T-010-curhum-23, T-010-curhum-24].
2. **Adak Hazinesi, *Cidâr* ve Hawting'e Kısmi İtiraz (Uri Rubin 1986):** Rubin, Cürhüm dönemine ait Kâbe duvarı (*cidâr* / *el-Cedere*) anlatısını (s. 99) ve Cürhüm liderinin Ebû Kubeys'ten vadideki deve kesimini izlemesini (s. 107) erken Hicr/Hatîm ritüel coğrafyası içinde değerlendirir [T-010-curhum-25]. Rubin, Hawting'in aksine Abdülmuttalib'in bulduğu eşyaların (ceylan, kılıç, süs) aslen *Hatîm*'e veya Kâbe içi hazine çukuruna (*hızâne*) bırakılmış adak armağanları olduğunu savunur ve Kâbe içi çukurun gerçekliğine dair Hawting'in kuşkusunu yersiz bulur (s. 115–117, dn. 133, 137) [T-010-curhum-25]. Buna karşılık Rubin de bu eşyaların Cürhüm liderince Kâbe dışına çıkarılıp Zemzem'e gizlenmesi hikâyesinde Yahudi modelinin etkisini kabul eder (s. 117–118 dn. 140) ve Hacerülesved'in kökenine dair erken rivayetlerin farklılıklarını gösterir (s. 118–120) [T-010-curhum-25].
3. **Klasik Siyer Bağlamı ve Süre Sınırı (Hatice Nur Ertürk 2022):** Ertürk, Cürhüm'ün taşkınlıkları, İsâf–Nâile olayı, Huzâa'nın Ezd göçüyle Mekke civarına gelişi, İsmâiloğullarının tarafsızlığı (Ezrakî çizgisiyle) ve Huzâa yönetiminin 3 veya 5 asır sürmesinin ardından Kusay b. Kilâb'ın Huleyl'in kızı Hubbâ ile evlenerek yönetimi devralmasını klasik kaynaklar ışığında özetler; Amr b. Luhay için doğum ve ölüm yıllarının bilinmediğini vurgular (s. 231–233) [T-010-curhum-26].

---

## Modül X — Kişi, Kabile & İttifak Ağı + Siyer Köprüsü

### 10.1. Kişiler ve Ayrı Soy Kayıtları

| Kişi / Figür | Kaynaklara Göre Rolü ve Ad Farkları | Tanık |
|---|---|---|
| **Mudâd b. Amr (büyük Mudâd)** | Cürhüm'ün ilk Mekke kralı; Hz. İsmâil'in kayınpederi (`es-Seyyide` / `Ri'le`), Nâbit'ten sonra Kâbe yöneticisi, Katûrâ (es-Sümeyda') galibi. | [T-010-curhum-07, T-010-curhum-11, T-010-curhum-16] |
| **Mudâd b. Amr b. el-Hâris b. Mudâd** | Ezrakî `1/90–100`'de kavmini zulümden sakındıran, Zemzem'in kuru yerine iki altın ceylan ve Kal'î kılıçları gömen, savaştan çekilip Kanvenâ–Haly'e giden, Ebû Kubeys'ten develerini izleyip ağıtı söyleyen önder. | [T-010-curhum-12] |
| **Amr / Âmir b. el-Hâris b. Mudâd** | İbn Hişâm `1/114–116`'da (`وليس بمضاض الأكبر`) iki ceylan ve köşe taşını gömüp Yemen'e giden ve ağıtları söyleyen lider; Taberî `2/284–285`'te **Âmir b. el-Hâris** (tövbe duası, gömü, `فأبادنا`); Ezrakî `2/41` adsız haberinde iki altın ceylan ve Kal'î kılıçları gece gömen önder. | [T-010-curhum-07, T-010-curhum-13, T-010-curhum-15] |
| **el-Hâris (ve el-Hâris b. Mudâd el-Asgar)** | *Esnâm* `1/8`'de Amr b. Luhay'ın kendisiyle velâyet çekişmesine girdiği Kâbe yöneticisi; Ya'kūbî `1/222` ve Mes'ûdî `1/189`'da son Cürhüm kralı; Süheylî `2/19`'da "gurbeti" darbımesel olan önder. | [T-010-curhum-09, T-010-curhum-17, T-010-curhum-18, T-010-curhum-19] |
| **Rebîa b. Hârise (= Luhay) & Sa'lebe b. Amr** | Ezrakî `1/93–95, 100`'de Sa'lebe b. Amr üç günlük savaşı yürüten Ezd lideridir; dağılmadan sonra Mekke idaresi ve hicâbeyi ilk alan **Rebîa b. Hârise (= Luhay)** olur ve sonradan Füheyre ile evlenir. | [T-010-curhum-12] |
| **Amr b. Luhay (Amr b. Rebîa)** | *Esnâm* `1/8` ve *Taberî* `2/284`'te Cürhüm'ü çıkaran Huzâa lideri; *Feth* `6/548`'de son Cürhüm yöneticisinin torunu; *Ezrakî* `1/100`'de savaştan sonraki Luhay–Füheyre evliliğinden doğan lider. | [T-010-curhum-05, T-010-curhum-09, T-010-curhum-12, T-010-curhum-15] |
| **Amr b. el-Hâris el-Gubşânî** | İbn Hişâm `1/117`'de savaş sonrası Kâbe yönetimini devralan Gubşân yöneticisi (savaş komutanı denmez); Taberî `2/285`'te Benî Kusay'ın ilk yönetici saydığı ve iki şiir parçası aktarılan kişi; Ezrakî `1/100`'de recez sahibi. | [T-010-curhum-07, T-010-curhum-12, T-010-curhum-15] |
| **Füheyre / Kam'a (4 ayrı soy kaydı)** | *Esnâm* `1/8`: Füheyre bint Amr b. el-Hâris **veya** Kam'a bint Mudâd; *Feth* `6/548`: Füheyre bint Amr b. el-Hâris b. Mudâd; *Taberî* `2/284`: Füheyre bint Âmir b. el-Hâris b. Mudâd; *Ezrakî* `1/100`: Füheyre bint Âmir b. Amr b. el-Hâris b. Mudâd b. Amr. | [T-010-curhum-05, T-010-curhum-09, T-010-curhum-12, T-010-curhum-15] |
| **Kâhine Tarîfe & Huleyl b. Hubeşiyye** | Tarîfe, Ezrakî `1/92–95`'te Me'rib yıkımını göçten önce haber veren ve humma sonrası dağılmayı yönlendiren kâhine (Süheylî `2/18`: kâhin İmrân b. Âmir ile); Huleyl, İbn Hişâm `1/117` ve Ezrakî `1/100`'de Huzâa'nın son Kâbe yöneticisi. | [T-010-curhum-07, T-010-curhum-12, T-010-curhum-19] |

### 10.2. Kabileler ve Hac Görevleri Dağılımı

- **Çatışma tarafları:** **Cürhüm**, **Katûrâ** (veya Amâlika), **Benî Bekr b. Abdümenât** (yalnız İbn Hişâm savaşında; yönetimden dışlanır), **Huzâa / Gubşân** ve **Ezd** (Ezrakî'de), **İsmâiloğulları** (Ezrakî'de tarafsız, *Esnâm* `1/8`'de Amr b. Luhay'ın yanında, Mes'ûdî `1/189`'da çıkaran taraf) [T-010-curhum-07, T-010-curhum-09, T-010-curhum-12, T-010-curhum-18].
- **Kureyş'in o sıradaki konumu:** İbn Hişâm `1/117`'ye göre Kureyş henüz Mekke içinde birleşmiş değildir; Kinâne arasında dağınık çadırlar ve aileler hâlinde yaşar [T-010-curhum-07].
- **Huzâa döneminde Mudar'da kalan üç hac görevi (`Taberî 2/285–286`):** **Sûfe** (el-Gavs b. Mürr: Arafat *icâze*si), **Benî Zeyd b. Advân** (sonuncusu Ebû Seyyâre: Müzdelife *ifâza*sı) ve **Benî Mâlik b. Kinâne / el-Kalemmes** (sonuncusu Ebû Sümâme: haram aylarda *nesî'*) [T-010-curhum-15].

### 10.3. Siyer Köprüsü

1. **`009-putlarmekke` (Putların Mekke'ye Getirilmesi):** Cürhüm'ün çıkarılmasıyla kurulan Huzâa egemenliği, Amr b. Luhay'ın Mekke'deki dinî nüfuzunun siyasî zeminidir; ancak iki olay kaynaklardaki sıralama farkları (özellikle Ezrakî `1/95, 100`) nedeniyle aynı yıla sabitlenmez [T-010-curhum-05, T-010-curhum-09, T-010-curhum-12].
2. **`004-kusay` (Kusay b. Kilâb ve Kureyş'in Toplanması):** Huzâa'nın son yöneticisi Huleyl b. Hubeşiyye (ve İbn Hacer `6/548`'de Ebû Gubşân el-Muhteriş b. Huleyl) döneminde Kâbe yönetimi Kusay'a geçer ve dağınık Kureyş kolları Mekke'de toplanır [T-010-curhum-05, T-010-curhum-07, T-010-curhum-12].
3. **`007-zemzem` (Zemzem'in Yeniden Bulunması — yak. 530–560):** Cürhüm döneminde kapanan veya kuruyan Zemzem kuyusu, Abdülmuttalib'in kazısıyla yeniden ortaya çıkar; kazıda bulunan eşyalar (İbn İshâk adsız: iki altın ceylan, Kal'î kılıçlar, zırhlar; Zührî: yalnız kılıçlar) bu dosyanın gömü rivayetleriyle doğrudan diyalog hâlindedir [T-010-curhum-06, T-010-curhum-08, T-010-curhum-13, T-010-curhum-14].

---

## Modül XI — Modern Uluslararası & Türk Akademisi + Açık Sorular

### 11.1. Uluslararası Akademi (Doğrudan Okunan Açık Çalışmalar)

- **G. R. Hawting (1980; çev. Kevser Özdoğan, 2019):** *Zemzem'in ve Kâbe'nin Kuyusu'nun Kaybolması ve Yeniden Bulunması* çalışmasında Cürhüm gömüsü rivayetlerindeki odak kaymasını (suyun kuruması vs. kuyunun kapatılması), `gazâleyi'l-Kâbe` ile `hacerü'r-rükn` ibarelerinin mabed açısından önemini ve Yahudi/Sâmirî kutsal eşya saklama gelenekleriyle benzerliğini inceler (`ceviri_okundu`; yazar önerisinin geçici olduğunu belirtir) [T-010-curhum-24].
- **Uri Rubin (1986):** *The Ka'ba: Aspects of its Ritual Functions and Position in Pre-Islamic and Early Islamic Times* (*JSAI* 8, s. 97–131) makalesinde Cürhüm dönemindeki Kâbe duvarını (*cidâr* / *el-Cedere*, s. 99), Cürhüm liderinin Ebû Kubeys sahnesini (s. 107) ve Zemzem'den çıkarılan eşyaların *Hatîm*/*Kâbe içi hazine* adakları olarak niteliğini çözümler; Kâbe içi çukurun gerçekliği konusunda Hawting'e itiraz ederken, eşyaların Kâbe dışına gizlenmesi motifinde Yahudi örneğini kabul eder (s. 115–120) [T-010-curhum-25].

*(Ücretli erişim duvarı nedeniyle tam metni okunamayan F. E. Peters 1994/2017, Uri Rubin 2024 ve R. G. Hoyland 2001/2002 bu bölümden çıkarılıp Modül XII.2'ye alınmıştır.)*

### 11.2. Türk Akademisi

- **Hatice Nur Ertürk (2022):** *Tevhitten Şirke Giden Süreçte Bir Figür: Amr b. Lühay* (*YDUILAF* 8/2, s. 227–242) makalesinde Cürhüm'ün Mekke yönetimi ve taşkınlıklarını, Ezd göçünü (yüzyıl tahmini göç bağlamındadır), Huzâa'nın 3 veya 5 asır süren iktidarını ve Amr b. Luhay'ın doğum/ölüm yıllarının bilinmediğini özetler [T-010-curhum-26].
- **Ahmet Önkal — TDV İslâm Ansiklopedisi, `"Cürhüm (Benî Cürhüm)"` (c. 8, s. 138, 1993) ve `"Huzâa"` (c. 18, s. 431, 1998) *(ikincil künye teyidi — madde metinleri okunmadı)*:** Her iki maddenin asıl sayfaları ([Cürhüm](https://islamansiklopedisi.org.tr/curhum), [Huzâa](https://islamansiklopedisi.org.tr/huzaa)) 403/robot engeli verdiği için açılmamıştır. Yalnızca yazar adı ve cilt/sayfa künyeleri iki ayrı açık ikincil PDF'ten doğrulanmıştır: `"Cürhüm"` (`8/138`) Vildan S. Coşkun (2019) [T-010-curhum-27] ve Hekim Tay (2013) üzerinden; `"Huzâa"` (`18/431`) Hekim Tay (2013) [T-010-curhum-28] üzerinden (Ertürk 2022 bu maddenin cildini `16/431`, `18/431`, `13/431` şeklinde tutarsız basmıştır). Engel sürdüğü için iki maddenin tam içeriği hakkında hüküm verilmez [T-010-curhum-27, T-010-curhum-28].

### 11.3. Açık Araştırma Soruları

1. İbn Hişâm (`1/114`) ve Taberî (`2/284–285`) gömü cümlelerinde geçen **köşe taşı (`حجر الركن`)** neden sonraki Zemzem kazı listelerinin hiçbirinde (`007-zemzem`) görünmemektedir ve bu ayrım sözlü anlatıların hangi aşamasında doğmuştur?
2. Aynı Kelbî havzasına dayanan metinler içinde neden *Ezrakî* (`1/96`) İsmâiloğullarını savaşta tarafsız, *Kitâbü'l-Esnâm* (`1/8`) ise Amr b. Luhay'ın müttefiki gösterir?
3. İbn Hişâm (`1/117`) ve Taberî'deki Benî Kusay itirazında (`2/285`) geçen **Amr b. el-Hâris el-Gubşânî** ile Kelbî çizgisindeki **Amr b. Luhay** aynı döneme ait iki farklı Huzâa kolu hafızasını mı, yoksa kuşak kaymasını mı yansıtır?
4. Cürhüm'ün akıbetine dair üç coğrafî anlatı (Yemen'e dönüş, Kanvenâ–Haly'de devam eden soy, Cüheyne toprağında İdam seliyle yok oluş) tek bir kabilenin farklı kollarına mı, yoksa farklı edebî geleneklere mi aittir?
5. Cürhüm'ün Mekke'deki dönemini veya çıkarılışını doğrulayabilecek çağdaş bir Arabistan yazıtı ilerideki epigrafik çalışmalarda ortaya çıkabilir mi?

---

## Modül XII — Doğrulanmış Tanık Arşivi ve Okunmayan Temel Kaynaklar

### 12.1. Doğrulanmış Tanık Özeti (`olaylar/010-curhum/taniklar.jsonl`)

Toplam **30 doğrulanmış tanık** (`T-010-curhum-01` .. `T-010-curhum-30`) — tüm klasik Arapça eserler doğrudan açılan OpenITI açık metinlerinden, Kur'an ve hadis metinleri açık API'lerden okunmuştur:

- **Birincil okundu (26):** Kur'an 22:25, 14:37, 2:125 (`01–03`); *Buhârî* 3364 (`04`); *Fethu'l-bârî* 6/547–549 (`05`); *Abdürrezzâk el-Musannef* 5/313–318 no. 9718 (`06`); *İbn Hişâm* 1/110–118 (`07`) ve 1/145–147 (`08`); *Kitâbü'l-Esnâm* 1/6–8 (`09`) ve 1/9 (`10`); *Ezrakî* 1/80–90 (`11`), 1/90–100 (`12`), 2/41 (`13`) ve 2/42–47 (`14`); *Taberî Târîh* 2/283–286 (`15`); *İbn Sa'd* 1/43, 54 (`16`); *Ya'kūbî* 1/222, 233 (`17`); *Mes'ûdî* 1/187–189, 219 (`18`); *Süheylî* 1/416, 2/7–19 (`19`); *Taberî*, *İbn Kesîr* ve *Kurtubî* 22:25 tefsirleri (`20–22`); *Uri Rubin 1986* (`25`); *Hatice Nur Ertürk 2022* (`26`); *Wikidata* Kâbe ve Zemzem (`29–30`).
- **Çeviri okundu (2):** *2. Makkabiler* 2:4–8 (`23`); *G. R. Hawting 1980 / çev. Kevser Özdoğan 2019* (`24`).
- **İkincil aktarım (2):** TDV DİA `"Cürhüm (Benî Cürhüm)"` — Ahmet Önkal, c. 8, s. 138 (`27`, açık ikincil künye: Coşkun 2019 DergiPark PDF) ve TDV DİA `"Huzâa"` — Ahmet Önkal, c. 18, s. 431 (`28`, açık ikincil künye: Tay 2013 Ankara Üniv. DSpace PDF).
- **Özet okundu (0):** Özet içermeyen Crossref kayıtları bu kategoriden çıkarılmıştır.

### 12.2. Bu Turda Okunmayan / Doğrudan Açılamayan Temel Kaynaklar ve Gerekçeleri

1. **Francis E. Peters (1994; e-baskı 2017), *Mecca: A Literary History of the Muslim Holy Land* (DOI `10.1515/9781400887361`):** Yayınevi erişim duvarı arkasındadır ve Crossref kaydında özet (`abstract`) bulunmaz; kitap değerlendirmelerinin açık bağlantıları da doğrulanmadığından metne hiçbir görüş yüklenmemiştir.
2. **Uri Rubin (2024), *Muhammad the Prophet and Arabia* (DOI `10.4324/9781003554639-12`, yalnız *"The Hands of Abū Lahab and the Gazelle of the Ka'ba"*, XII/93–98; *"Ḥanīfiyya and Ka'ba"* ayrı kayıt gerektirir):** Ücretli erişim duvarı arkasındadır ve Crossref kaydında özet bulunmaz; bu nedenle kullanılmamış, yerine açık tam metni okunan **Uri Rubin (1986, *JSAI* 8)** çalışması alınmıştır.
3. **Robert G. Hoyland (2001; e-baskı 2002), *Arabia and the Arabs* (DOI `10.4324/9780203455685-6`, *"South Arabia"*, s. 48–69):** Ücretli erişim duvarı arkasındadır ve Crossref kaydında özet bulunmaz; epigrafi ve göç iddiaları için metni okunmadan atıf yapılmamıştır.
4. **TDV İslâm Ansiklopedisi tam madde metinleri (`islamansiklopedisi.org.tr/curhum` ve `islamansiklopedisi.org.tr/huzaa`):** Site HTTP 403/robot engeli verdiği için açılmadı; yalnız iki ayrı açık ikincil PDF'ten yazar, cilt ve sayfa künyeleri teyit edildi, içeriklerine dair hüküm verilmedi.
5. **Fâkihî (*Ahbâru Mekke*), Takıyyüddin el-Fâsî (*Şifâü'l-garâm*) ve İbnü'l-Esîr (*el-Kâmil*):** Bu turda Cürhüm fasılları doğrudan açılmadığından yeni alıntı aktarılmamıştır.
6. **403 veren ilk teslim adresleri (`shamela.ws/book/...` ve `ar.wikisource.org/...`):** İlk denetimde 403 verdikleri için `taniklar.jsonl`'den çıkarılıp doğrudan açılan OpenITI ham metin adresleriyle değiştirilmiştir.
