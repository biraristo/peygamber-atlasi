# İbn Hişâm'da yerini bulup okuduğum olaylar: cilt -> kimlikler
IH={1:'fil dogum sutanne gogus oksuz ebutalib suriye coban ficar hilf hatice zeydogul kabe aliyanina varaka fetret duha erkam velid alay gizlidinle ibnmesud iskence bilal ammar habes1 habes2 hamza omer hanifler hums sihab umare',
2:'boykot boykotson tufeyl irasi habesheyet haticeolum ibndugunne osmanhimaye suveyd iyas akabe0 akabe1 akabe2 sadubade amrput suheyb ayyas plan magara ummumabed sozlesme kardeslik esad ezan finhas humma nebtel kible bedir bedirmucadele ebuleheb esir zeynebgoc ebulas umeyr kaynuka kizlar isra',
3:'sevik kab muhayyisa uhud uhudayril okculat hamzaolum olduhaberi hamraulesed reci rika gavres dume hendek safiyyehala nuaym kurayza rafi lihyan mureysi cuveyriye ebucendel ebubasir hayber merhab fedek safiyye haccac',
4:'umre meymune bozma ebusufyanelci fetih fadale putlar oldurulecek anahtar huneyn attab kabzuheyr tebuk hicr ekidir ucler hac9 temim dimam abdulkays hanife adih himyer fervecuzami hariskab kinde aliyemen veda imamet ureyne sumame habat selasil ummukirfe useyr amrumeyye sakife zehir'}
IH[3]+=' zehir';IH[4]=IH[4].replace(' zehir','')
IHC={i:c for c,s in IH.items() for i in s.split()}
VK='ebva buvat nahlebatn bedir asma ebuafek kaynuka sevik kudr kab gatafan bahran karde uhud hamraulesed katan sufyanhalid reci maune nadir bedir2 rafi rika dume mureysi hendek kurayza lihyan gamr zulkassa zeydseri avf fedekali ummukirfe useyr ureyne hudeybiye hayber serriye7 umre serriye8 mute selasil habat hadira fetih uzza cezime huneyn taifkus tebuk'.split()
TN={'hendek':"Vâkıdî Zilkade 5'i (Mart-Nisan 627), İbn İshak bir ay öncesini, Şevval 5'i verir.",
'mureysi':"Vâkıdî Şaban 5'i (Ocak 627), İbn İshak Şaban 6'yı (Aralık 627-Ocak 628) verir. İfk olayının yılı da buna bağlıdır.",
'ifk':"Mustalikoğulları seferine bağlıdır. Vâkıdî o sefer için 627 başını, İbn İshak 627 sonunu verir.",
'rika':"Vâkıdî Muharrem 5'i (Haziran 626), İbn İshak dördüncü yılı, yani 625 sonbaharını verir.",
'lihyan':"Vâkıdî Rebîülevvel 6'yı (Temmuz-Ağustos 627), İbn İshak Cemâziyelevvel 6'yı (Eylül-Ekim 627) verir.",
'hayber':"Vâkıdî'nin listesi Cemâziyelevvel 7'yi (Eylül 628), İbn İshak Muharrem 7'nin sonunu (Haziran 628) verir."}
for c,s in {1:'kasim',2:'rukane buas ummuseleme suraka medine mescit',3:'aliamr saad halid',4:'mektup safvan sima ensarkirgin tay muaz usame hastalik vefat defin zeynebhuzeyme'}.items():
    for i in s.split(): IHC[i]=c
