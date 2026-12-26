# Arka plan kayıtları

Kur'an'daki bir anlatım daha önceki din ve toplumların metinlerinde de geçiyorsa o metin burada tutulur. Benzerlik "oradan alındı" demek değildir. Her kayıt önce eski anlatıyı, sonra Kur'an'dakini, sonra ortak ve farklı yanları yazar.

## Dosyalar

- `eserler.txt`: eserlerin künyesi. Tarih, eldeki yazılı biçimin tahmini aralığıdır. Son sütunlardan `kuran_oncesi` şu üç değeri alır: `evet`, `tartismali`, `hayir`.
- `cc-metinleri.csv`: Corpus Coranicum'un 713 karşılaştırma metni ve denetim sonucu. Araçla üretildi, elle değiştirilmez.
- `kayitlar/*.txt`: arka plan kayıtları.
- `yalniz-sozcuk.csv`: yalnız bir sözcüğü ortak olduğu için kayda bağlanmayan metinler ve nedeni.
- `kapsam.md`: 114 surenin kapsamı ve taramada görülmeyen ayetler. `arka_plan.py kapsam` üretir.
- `peygamber-ozetleri.json`: her peygamber için kısa özet, benzer ve farklı yanlar.

`python3 sistem/araclar/arka_plan.py yaz` bu dosyalardan `sistem/veri/*.arkaplan.csv` tablolarını üretir. Tablolar elle değiştirilmez.

## Kayıt biçimi

```
@kimlik|peygamberler|konu|tür|güven|âyet yerleri
O: önceki metinde ne anlatıldığı
K: Kur'an'da ne anlatıldığı
=: ortak olan
#: farklı olan
B: Mekke ya da Medine'de bilindiğine dair kanıt (yoksa satır yazılmaz, sayfa "kanıt bulunamadı" der)
I: itiraz ya da belirsizlik
Y: kim karşılaştırdı (Corpus Coranicum'un andığı adlar kendiliğinden eklenir)
W: metnin yeri | o yerde ne dendiği
```

Tür: `hikaye`, `motif`, `soz`, `hukum`, `tarih`. Güven: `yuksek`, `orta`, `dusuk`. Güven, benzerliğin gücüdür. Aktarımı ya da ödünç almayı göstermez.

Metnin yeri dört biçimde yazılır:

| Biçim | Anlamı | Okuma düzeyi |
|---|---|---|
| `c123` | Corpus Coranicum'daki 123 numaralı metin | Asıl metinle tuttuysa "metin", yoksa "ikincil" |
| `s:Genesis 2.7` | Sefaria'daki İngilizce çeviri okundu | ikincil |
| `a:...` | Sefaria'daki İbranice ya da Aramice asıl okundu | metin |
| `x:eser yer` | Metin bu çalışmada açılmadı, genel bilgiden yazıldı | acilmadi |

Tevrat'ın bölüm ve cümle numaraları İbranice baskıya göredir. Bazı çevirilerde bir iki cümle kayar (örnek: Tesniye 29:13-14, bazı çevirilerde 29:14-15).
