# no | pasaj | kaynak | ayet | baş | son | Türkçe | katman | yön | kök | söz | not
B="bag"; S="sebep"; DS="destekler"; F="farkli-gorus"; K="kendi"; Y="yazarin-kendi-sozu"; R="rivayet"; N="adsiz-aktarim"; AD="adiyla-aktarim"
i=lambda x:x+"-adem"
L=[
(184,i("005-027-032"),"razi","5:27","لما كفر أهل الكتاب","التحذير عن الحسد","Kitap ehli Muhammed'i kıskandığı için inkâr edince, Allah onlara Âdem'in oğlunu ve kıskançlığın onu kötü sona düşürdüğünü anlattı; amaç kıskançlıktan sakındırmaktır",B,DS,K,Y,"Saydığı beş bağdan beşincisi"),
(185,i("007-031-032"),"mevsuat","7:31","أن النساء كن يطفن عراة","عند كل مسجد","İbn Abbas: Kadınlar Kâbe'yi çıplak tavaf ederdi, yalnız bir parça bez örterdi; 'Her mescitte süsünüzü takının' ayeti indi",S,DS,"R-kissa-0046",R,"Saîd b. Cübeyr yolu; Müslim 3028 ve Taberî"),
(186,i("007-031-032"),"taberi","7:31","يقول تعالى ذكره لهؤلاء","من حلال رزقه","Allah bunu, Kâbe'yi çıplak tavaf eden ve helal yiyeceği kendilerine yasaklayan Arap müşriklerine söylüyor",B,DS,K,Y,""),
(187,i("007-035-036"),"mevsuat","7:35","قال مقاتل بن سليمان: ﴿يا بني آدم﴾","وحده","Mukātil: 'Ey Âdemoğulları' sözüyle Arap müşrikleri, 'elçiler' ile yalnız Muhammed kastedilir",B,DS,K,AD,"Aynı sayfada İbn Atıyye'nin bu daraltmaya itirazı aktarılır"),
(188,i("007-189-190"),"asur","7:189","للمشركين من العرب لأنهم","جميع البشر","'Sizi yarattı' sözündeki 'siz', Arap müşrikleridir; bu kanıtlar onlar için getirilir, hüküm bütün insanları kapsasa da",B,DS,K,Y,""),
(189,i("007-189-190"),"asur","7:189","لقريش خاصة، والنفس الواحدة","وعبد الدار","Bazı müfessirler: Söz yalnız Kureyş'edir; 'tek kişi' Kusay b. Kilâb'dır, oğullarına Abdümenâf, Abdüluzzâ, Abdüddâr adını verdi",B,F,K,N,"İbn Âşûr başkalarından aktarır; bu okumada ayet Âdem'i anlatmaz"),
(190,i("020-115-123"),"sevkani","20:115","والمراد من الآية تسلية","فقد نقض أبوهم آدم","Bir görüşe göre amaç Peygamber'i teselli etmektir: Âdemoğullarının şeytana uyması eskidir; çağdaşları sözünü bozduysa ataları Âdem de bozmuştu",B,DS,K,AD,"Taberî ile Kuşeyrî'den aktarır; İbn Atıyye, Âdem'in inkârcılara benzetilmesine itiraz eder"),
(191,i("022-005-005"),"semer","22:5","يعني: يا كفار مكة","بدء خلقكم","Ey Mekke inkârcıları, ölümden sonra dirilişten kuşkudaysanız ilk yaratılışınıza bakın",B,DS,K,Y,""),
(192,i("023-012-012"),"asur","23:12","مراعى فيه التعريض بالمشركين","موجب العلم","Haberin yeminle pekiştirilmesi müşriklere dokundurmadır: bildikleri hâlde gereğini yapmadıkları için bunu inkâr eden yerine konurlar",B,DS,K,Y,""),
(194,i("037-011-011"),"hayyan","37:11","فاستخبرهم، والضمير لمشركي","لشدة بطشه وقوته","'Onlara sor' sözü Mekke müşriklerinedir; gücüyle ünlü Ebü'l-Eşed b. Kelede hakkında indiği de söylenmiştir",B,DS,K,Y,"Kişi adını 'denildi' diye aktarır"),
(196,i("038-071-085"),"hayyan","38:71","احتجاج على قريش","لا من قبل نفسه","'Yüce topluluk tartışırken benim bilgim yoktu' sözü, getirdiğinin kendisinden değil Allah'tan olduğuna dair Kureyş'e kanıttır",B,DS,K,Y,"69. ayet için"),
(197,i("040-067-067"),"durr","40:67","عن ربكم أنه يحييكم","يكذبون بالبعث","İbn Cüreyc: Sizi öldürdüğü gibi dirilteceğini anlayasınız diye; bu söz Mekkelileredir, dirilişi yalanlıyorlardı",B,DS,K,AD,"İbnü'l-Münzir'den"),
(198,i("004-001-001"),"asur","4:1","تعريضا بعوائد الجاهلية","وأبناء أعمامهم","Câhiliye âdetlerine dokundurmadır: akrabalık adına birbirlerinden istekte bulunur, ama akrabanın hakkını çiğner, yetimlere haksızlık ederlerdi",B,DS,K,Y,"'Akrabalık' sözünün bir okunuşu için"),
(199,i("018-050-050"),"asur","18:50","والاستفهام مستعمل في الإنكار","يعبدون الجن","'Onu ve soyunu dost mu ediniyorsunuz?' sorusu, cinlere tapan müşrikleri azarlar",B,DS,K,Y,""),
(200,i("092-003-003"),"mevsuat","92:2","أن أبا بكر الصديق اشترى بلالا","سعي أبي بكر وأمية وأبي","İbn Mes'ûd: Ebû Bekir, Bilâl'i Ümeyye b. Halef ile Übey b. Halef'ten satın alıp Allah için azat etti; surenin başından 'Çabanız çeşit çeşittir' sözüne kadarı indi",S,DS,"R-sistem-0024",R,"Ebû İshak yolu; İbn Asâkir"),
]
