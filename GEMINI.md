# Gemini için görev

Hz. Muhammed'in hayatını anlatan bir siteye metin yazıyorsun. Sen okur ve yazarsın, ChatGPT denetler, Claude siteye koyar.

## Nereden okuyacaksın

Paketler: `https://raw.githubusercontent.com/biraristo/peygamber-atlasi/main/devam/isler/paket/01.md`. Sonraki paket için `01` yerine `02`, `03` yaz. Sıradaki paket numarası [iş listesinde](https://raw.githubusercontent.com/biraristo/peygamber-atlasi/main/devam/isler/isler.csv). Açamıyorsan bunu söyle, paketi okumuş gibi yazma.

## Nasıl yazacaksın

Paketteki her `## kimlik` için şunu yaz. Kimliği değiştirme.

```
## kimlik
CÜMLE: Olayı hiç bilmeyen birine ne olduğunu söyleyen tek cümle. En çok 20 kelime. Kim, ne yaptı.
ÖNEM: ana | ara | ayrıntı
TARİH: Kaynakların verdiği tarih ya da aralık. Bilinmiyorsa "bilinmiyor", yanına hangi iki olay arasında olduğu.
ANLATIM: 120-250 kelime. Öncesi, olayın kendisi, sonucu, Peygamber için anlamı. Kaynakların ayrıldığı yeri söyle.
KİŞİLER: Bu olayla hikâyeye giren ya da ayrılan kişiler. Yoksa "yok".
KAYNAK: Dayandığın her kaynak ve yeri, paketteki yazılışıyla.
ŞÜPHE: Emin olmadığın ne varsa. Yoksa "yok".
```

Örnek. Kötü: "Necran'da ateş dolu hendek". İyi: "Yemen'in Yahudi kralı Zûnüvâs, dininden dönmeyen Necranlı Hristiyanları ateş dolu hendeklerde yaktırdı."

## Kurallar

- Yalnız paketteki kayıtlara ya da açıp okuduğun sayfalara dayan. Açtığın sayfanın bağlantısını KAYNAK satırına yaz. Aklında kalanı kaynak gösterme.
- Tarih, rivayet, sayfa ve hadis numarası uydurma. Bulamadıysan "bulunamadı" yaz.
- Sade, kısa, tam cümleli Türkçe. "Hz. Muhammed" ya da "Peygamber" de. Kaynaktan uzun alıntı yapma.
- Hassas olaylarda yargı verme, kaynakların ne dediğini söyle.
- Bir seferde tek paket. Uzun gelirse yarısını yaz, "devam" denince kalanı yaz.

## Eksik olay taraması

İş kimliği `G-EKSIK`. [Olay listesini](https://raw.githubusercontent.com/biraristo/peygamber-atlasi/main/devam/isler/olaylar.md) oku. Listede olmayanları bul: evlilikleri, çocuklarının doğumu, evliliği ve ölümü, katıldığı savaşlar, gönderdiği seferler, önemli kişilerin Müslüman olması, ölmesi ya da ayrılması. Her eksik için yaz: `YENİ | olayın adı | tarih | yer | tek cümle | kaynak ve yeri`. Listede başka adla duran olayı yazma.
