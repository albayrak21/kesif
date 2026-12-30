# Keşif

Harita tabanlı mekan keşif uygulamasının deneme sürümü. Harita İstanbul ve Mersin'de açık. Kayıtlar: Maltepe'deki hastaneler, çiçekçiler ve spor salonları; Mersin'deki spor salonları ve tekel büfeleri; İstanbul ve Mersin'deki AVM'ler; İstanbul'un otoparkları ve eczaneleri.

Site: https://albayrak21.github.io/kesif/
Yönetim: https://albayrak21.github.io/kesif/yonetim.html (yalnızca yönetici hesapları)

## Dosyalar

- `index.html`: uygulama (tek sayfa). Mekanları veritabanından okur; veritabanına ulaşamazsa `mekanlar.json`'daki son kopyayı kullanır.
- `yonetim.html`: yönetici girişi ve mekan düzenleme.
- `kategoriler.json`: kategori ve filtre tanımları. Filtre paneli ve yönetim formu bu dosyadan çizilir.
- `mekanlar.json`: mekan kayıtlarının yedek kopyası.
- `sinirlar.json`: İstanbul ve Mersin'in ilçe sınırları, Maltepe'nin mahalle sınırları.

## Uygulama olarak kurma ve paylaşım kartı

- `manifest.webmanifest`, `ikon/` ve `sw.js` siteyi telefona "ana ekrana ekle" ile uygulama gibi kurulabilir yapar. `sw.js` yalnızca sitenin kendi dosyalarına dokunur: önce ağdan alır, ağ yoksa son kopyayı verir (güncelleme gecikmez). Veritabanı, harita karoları ve dış kitaplıklar önbelleğe alınmaz. `yonetim.html` hiç önbelleğe alınmaz.
- Sayfam'da "Keşif'i ana ekrana ekle" kutusu: tarayıcı destekliyorsa düğme, iPhone'da adım adım açıklama.
- `og.png` (1200×630) ve `index.html`'deki `og:` / `twitter:` etiketleri, bağlantı WhatsApp gibi uygulamalarda paylaşılınca görünen kartı verir. `#` sonrası sunucuya gitmediği için mekan ve liste bağlantılarında da aynı genel kart görünür.

## Ölçüm

- Çerez yok, kalıcı kimlik yok, IP tutulmaz. Olaylar veritabanındaki `olay` tablosuna `olay_yaz` fonksiyonuyla yazılır; tabloyu yalnızca yöneticiler okur, 180 günden eski satırlar her gece silinir (`olay-temizle`).
- Olaylar: açılış (cihaz türü, uygulama olarak mı açıldı, yeni / geri dönen, gelinen site, bağlantı türü), arama (aranan metin, sonuç sayısı), kategori ve kullanılan filtre alanları, açılan mekan sayfası, sekme, paylaşım, kurulum, veri yükleme hatası. Kişisel yerler ölçülmez.
- Oturum sekme başına rastgele bir kimliktir, sekme kapanınca biter. "Geri dönen" bilgisi tarayıcıdaki son ziyaret tarihinden hesaplanır; tarihin kendisi gönderilmez.
- Yalnızca yayındaki sitede çalışır. Tarayıcıda "izleme yapma" (GPC / DNT) açıksa gönderilmez. Kendi tarayıcında kapatmak için adresin sonuna `#olcum-kapali`, geri açmak için `#olcum-acik` yaz.
- Özet: yönetici hesabıyla `select olay_ozet(7);` (son 7 gün: oturumlar, cihazlar, sonuçsuz ve sık aramalar, kategoriler, filtreler, paylaşımlar).

## Veri ve lisanslar

- Mekan kayıtları Supabase (Postgres) veritabanında tutulur. Herkes okuyabilir; yalnızca yönetici listesindeki hesaplar yazabilir. Her değişiklik kim yaptı bilgisiyle geçmişe kaydedilir.
- Sayfadaki anahtar herkese açık (publishable) anahtardır; yetkiler veritabanı kurallarıyla (RLS) sınırlıdır.
- Hastane bilgileri hastanelerin kendi sitelerinden ve resmi kaynaklardan derlenmiştir. Doğrulama sürüyor; bilinmeyen değerler boş bırakılır.
- `osm_ref` alanı boş olan spor salonu kayıtları OpenStreetMap'ten değil, proje sahibinin derlediği bilgilerden gelir ve teyit bekler; bunlar ODbL kapsamında değildir.
- Çiçekçi, spor salonu ve AVM kayıtları OpenStreetMap'ten türetilmiştir: © OpenStreetMap katkıcıları, ODbL 1.0 (https://www.openstreetmap.org/copyright). `mekanlar.json` içinde `osm_ref` alanı dolu olan kayıtlar bu türetilmiş veritabanıdır ve ODbL 1.0 ile kullanılabilir.
- Mersin'deki spor salonu ve tekel büfesi kayıtlarının çoğu ile bazı kayıtların konumu Overture Maps Foundation'ın Places verisinden alınmıştır (overturemaps.org; kaynakları Meta, Foursquare, Microsoft ve diğerleri; CDLA-Permissive-2.0 ve Apache-2.0).
- İSPARK otopark kayıtları (`ispark-` ile başlayan kimlikler) İBB Açık Veri Portalı'nın İSPARK servisinden alınmıştır: İstanbul Büyükşehir Belediyesi / İSPARK A.Ş., İBB Açık Veri Lisansı (https://data.ibb.gov.tr). Ad, konum, tür, kapasite, saatler, ücretsiz süre, aylık abonelik ve tarife bu kaynaktandır; değişebilir.
- Diğer otopark kayıtları (`otopark-` ile başlayan kimlikler) OpenStreetMap'ten türetilmiştir (© OpenStreetMap katkıcıları, ODbL 1.0). Adı OSM'de olmayanların adı türünden üretilmiştir ve teyit bekler.
- Eczane kayıtları (`eczane-` ile başlayan kimlikler) OpenStreetMap'ten türetilmiştir (© OpenStreetMap katkıcıları, ODbL 1.0). Bu kayıtlar henüz `mekanlar.json` yedeğinde yoktur; veritabanının herkese açık okuma servisinden (`/rest/v1/mekan?kategori=eq.eczane`) aynı lisansla alınabilir.
- Restoran, kafe ve tatlı, güzellik ve bakım, araç hizmetleri kayıtları ile İstanbul'daki spor salonu ve çiçekçi kayıtlarının bir kısmı (`fsq-` ile başlayan kimlikler) Foursquare Open Source Places verisinden alınmıştır: © Foursquare Labs, Inc., Apache License 2.0 (sürüm 2026-09-15). Veri değiştirilmiştir: İstanbul'a kırpıldı, 2023 öncesi güncellenmiş ve kapanmış kayıtlar atıldı, Foursquare kategorileri Keşif kategorilerine ve türlerine çevrildi, ad, telefon ve web adresleri biçimlendirildi, çift kayıtlar birleştirildi, ilçe konumdan hesaplandı. Kayıtlar teyit bekler. Bu kayıtlar `mekanlar.json` yedeğinde yoktur; veritabanının herkese açık okuma servisinden alınabilir.
- Tarihi ve turistik yer kayıtları (`wd-` ile başlayan kimlikler) Wikidata'dan alınmıştır (CC0 1.0; https://www.wikidata.org). Ad, konum, tür, yapım yılı ve tescil bilgisi oradandır; ilçe konumdan hesaplanmıştır. Ayasofya ve Kariye'de Wikidata'daki müze türü, 2020'den beri cami oldukları için çıkarılmıştır.
- Sınırlar: © OpenStreetMap katkıcıları, ODbL 1.0.
- Harita: Leaflet ve Leaflet.markercluster.

## Konum

- "Konumum" düğmesine basılınca tarayıcı konum izni ister. İzin verilirse konum haritada gösterilir ve sonuçlar yakınlığa göre sıralanır.
- Konum tarayıcıda, sayfa açıkken kullanılır. **Geçici (test dönemi):** konum düğmesi açıkken konum, ölçüm açıksa `konum_kayit` tablosuna da yazılır (yalnız yöneticiler görür, 30 günde silinir, yayından önce kaldırılacak; `sql/konum_kayit.sql`). Harita karoları, her harita kullanımında olduğu gibi, görüntülenen bölge için karo sunucusundan indirilir.
- Yönetim sayfasındaki "Bulunduğum yeri kullan" düğmesi, yöneticinin konumunu yalnızca koordinat alanına yazar; kaydedilirse mekanın konumu olur. Sokak haritası karoları OpenStreetMap verisinden üretilir.

## Hesaplar, Sayfam, favoriler ve listeler

- Sekmeler: Harita | Keşfet | Sayfam. Favori ve liste için giriş gerekir (e-posta + şifre). Giriş yapmadan yıldıza ya da liste düğmesine basılınca giriş penceresi açılır; giriş bitince istenen işlem yapılır.
- Her hesabın bir kullanıcı adı vardır (3–20 karakter: küçük harf, rakam, nokta, alt çizgi). Hesap açarken seçilir; e-posta doğrulaması açıksa ilk girişte profil oluşur. E-posta adresi kimseye gösterilmez.
- Sayfam: profil (kullanıcı adı, görünen ad), "Favorilerim" ve adlandırılmış listeler. Liste oluşturma, ad değiştirme, silme, yer çıkarma, haritada gösterme ve paylaşma buradan yapılır. Yer eklemek için kartlardaki ya da işletme sayfasındaki yıldız / liste düğmesi kullanılır.
- Her listenin görünürlüğü var: **Gizli** (yalnız sahibi), **Bağlantıyla** (bağlantıyı bilen görür, profilde çıkmaz), **Herkese açık** (profilde listelenir). Yeni listeler ve Favorilerim gizli başlar.
- Kişinin sayfası: `#@kullanıcıadı`; liste bağlantısı: `#l=<liste kimliği>`. Bağlantı listenin güncel hâlini gösterir. Keşfet'teki arama kullanıcı adlarında da arar (`@` ile başlarsa kişiler öne gelir). Başkasının listesi haritada gösterilebilir ya da "Listelerime kopyala" ile kopyalanabilir.
- "En çok favorilenenler" sayımı hesaplardaki favori listelerinden gelir (kişi başına bir); kimin favorilediği gösterilmez.
- Hesaplardan önce tarayıcıda (localStorage) tutulan favori ve listeler için Sayfam'da bir kez "Hesabıma aktar" sorulur. Eski `#liste=` bağlantıları (o anki kopya) hâlâ açılır.
- Veritabanı: `profil`, `liste`, `liste_mekan` (RLS: herkes yalnız kendi kayıtlarını okur/yazar). Başkalarının sayfası yalnız `profil_getir`, `liste_getir`, `kullanici_ara`, `kullanici_adi_durumu` fonksiyonlarıyla okunur. Sınırlar: hesap başına 100 liste, liste başına 1000 yer.
- **Başkasının listesi:** "Kaydet" → liste sahibinde kalır, Sayfam → "Kaydettiğim listeler"de güncel hâli görünür (sahibi gizlerse yalnız "artık paylaşmıyor" yazar). "Kopyasını al" → bağımsız, gizli bir kopya senin olur; içindeki kişisel yerler de kopyalanır. Kaydedilenler "Göster" menüsünde "Kaydettiklerim" altında da var. En çok 200 kayıt.
- **Kendi yerin:** Haritadaki "Yer ekle" düğmesi ya da haritaya uzun basma / sağ tık → nokta → ad, not, listeler. Yer genel haritada ve aramada görünmez; yalnız eklendiği liste kimlere açıksa onlara görünür (hiçbir listede değilse yalnız sahibine). Sayfam → "Yerlerim"den açılır; düzenlenir, taşınır, silinir. İl/ilçe konumdan veritabanında bulunur. En çok 2000 yer.
- Veritabanı (ek): `kisisel_yer`, `liste_yer` (listedeki kişisel yerler), `liste_kayit` (kaydedilen listeler); fonksiyonlar `liste_kaydet`, `kayitli_listeler`, `liste_kopyala`.
- Puanlar henüz hesaba bağlı değil (tarayıcıya özel cihaz numarasıyla).

## İşletme sayfası

- Her kaydın kendi sayfası ve adresi var: `https://albayrak21.github.io/kesif/#mekan=<kimlik>`. Kart, iğne, Keşfet ya da arama sonucuna basınca açılır; bağlantı paylaşılabilir, tarayıcının geri tuşu çalışır.
- Telefonda tam ekran açılır; geniş ekranda filtre paneli ve listenin yerini alır, harita yanında açık kalır.
- Bölümler: hızlı eylemler (Ara, Yol tarifi, Web sitesi, Haritada), "İşletmenin anlattıkları", "Özellikler" (kategori tanımından), "İletişim ve konum", "Yakındaki benzer yerler", kaynak.
- "İşletmenin anlattıkları" işletme sahibinin gireceği bilgilerdir ("İşletme beyanı" etiketiyle, Keşif'in derlediği bilgilerden ayrı gösterilir ve onları değiştirmez). Sahiplenme henüz yok; şimdilik bu bölüm boş görünür.

## Puanlar

- Herkes bir yere 1–5 yıldız verebilir; tarayıcıya özel rastgele bir cihaz numarasıyla tutulur (cihaz başına yer başına bir puan, değiştirilebilir ve kaldırılabilir). Bu test aşaması çözümüdür; canlıda puanlar hesaplara bağlanacaktır.
- Hastanelerde puanlama kapalıdır (`kategoriler.json`'da `"puanlama": false`; veritabanı da aynı kuralı denetler).
- Sıralama ağırlıklı puanla yapılır: (5 × kategori ortalaması + puanların toplamı) / (5 + puan sayısı). Böylece tek bir 5 yıldızlı puan, çok sayıda yüksek puanın önüne geçmez.
- Liste "Puana göre / Yakınlığa göre / Ada göre", arama sonuçları "En iyi eşleşme / Puana göre / Yakınlığa göre" sıralanabilir. Keşfet'te "En yüksek puanlılar" rafı vardır.

## İşletme fotoğrafları

- Fotoğraflar işletme sayfasında gösterilir; büyük görünümde ok tuşlarıyla gezilir.
- Şimdilik yöneticiler yönetim sayfasından yükler. Yer başına hak varsayılan 5'tir, yönetimden artırılabilir (0–50).
- Yüklemeden önce tarayıcıda en uzun kenarı 1600 piksele (ve 480 piksellik küçük boya) küçültülür, webp'ye çevrilir; konum dahil dosya bilgileri silinir. Dosyalar Supabase'in `mekan-foto` deposunda herkese açık olarak durur.

## Otoparklar

- İstanbul'un bütün ilçelerinde: İSPARK'ın resmi listesindeki otoparklar ve OpenStreetMap'te kayıtlı, herkese açık görünen diğer otoparklar (özel, personel, site, TIR ve müşteri otoparkları ayıklandı; İSPARK ile aynı yerdeki OSM kayıtları atıldı).
- "İşletmeci" filtresi: İSPARK, İlçe belediyesi, Özel ve diğer. Belli bir belediyenin otoparkları için ilçeyi seçip "İlçe belediyesi"ni işaretle.
- Diğer filtreler: tür (kapalı/katlı, açık alan, yol üstü), ücret, 7/24, ilk dakikalar ücretsiz, aylık abonelik.
- Tarife, kapasite, çalışma saatleri ve işleten kurum "bilgi" alanlarıdır (`kategoriler.json`'da `bilgiler`): süzmede kullanılmaz, işletme sayfasında gösterilir, yönetimden düzenlenir.
- Anlık doluluk: İSPARK otoparklarının boş yer sayısı, kullanıcının tarayıcısından doğrudan İBB'nin açık servisinden okunur (`kategoriler.json`'da `canli_doluluk`). Veritabanına istek gitmez, kayıt tutulmaz. Yalnız bir İSPARK kaydı ekrandayken, en çok 5 dakikada bir yenilenir; 15 dakikadan eski veri gösterilmez. "Şu an boş yer var" filtresi tarayıcıda süzer.

## Sinemalar

- Yalnız açık olduğu doğrulanan sinemalar (şimdilik İstanbul). Filtreler: zincir, özel salonlar (IMAX, 4DX, ScreenX…), ses sistemi, program, gösterim, lazer projeksiyon, AVM içinde, otopark, tekerlekli sandalyeye uygunluk. Zinciri olmayana `bagimsiz`, özel salonu bulunmayana `[]` yazılır; boş bırakılırsa filtrede "bilgisi eksik" sayılır. Seans tutulmaz; mekan sayfasındaki web bağlantısı sinemanın kendi seans sayfasına gider.

## Eczaneler

- İstanbul'un bütün ilçelerinde, OpenStreetMap'te kayıtlı eczaneler. Adsız kayıtlar, il dışında kalanlar, medikal/ortopedi mağazaları ve ecza depoları ile aynı yerdeki çift kayıtlar ayıklandı.
- Nöbetçi eczaneler: İzmir'de belediyenin açık servisinden tarayıcıyla canlı okunur (`kategoriler.json`'da `nobet`); veritabanında tutulmaz. Listenin geçerliliği servisteki başlangıç saatinden sonraki 24 saattir.
- Eczaneler seçiliyken listenin üstünde ve her eczanenin sayfasında İstanbul Eczacı Odası'nın resmi nöbetçi eczane sayfasına bağlantı var (`kategoriler.json`'da `baglantilar`: `{ il, etiket, kaynak, adres }`; `il` verilirse yalnızca o ilde görünür). Bağlantı yalnızca yönlendirir, oradaki bilgi bu siteye kopyalanmaz.

## Keşfet

- Telefonda alttaki, geniş ekranda üstteki sekmelerle Harita, Keşfet ve Sayfam arasında geçilir.
- Keşfet'te iki liste var: "En çok favorilenenler" ve "Son eklenenler". İkisi de harita sekmesindeki seçime (il, ilçe ya da taranan alan, kategori, filtreler) uyan kayıtlardan çizilir. Eklenme tarihi, veritabanındaki değişiklik geçmişinde kaydın ilk eklendiği andır. Seçili il ve kategorinin en son eklenen 1000 kaydı `mekan_eklenme_son(il, kategori)` ile alınır (`sql/son_eklenenler.sql`).
- Arama bütün il ve kategorilerde ad, ilçe, il ve adrese bakar; kategori adları ve filtre seçenekleri (marka, branş, özellik) için filtre önerir. Sonuca basınca harita o kayda gider.
- Haritayı kaydırınca ya da yakınlaştırınca "Bu alanı tara" düğmesi çıkar; basınca liste o anki harita alanıyla sınırlanır (seçili kategori ve filtreler geçerli kalır).

## Büyük kategoriler
- `kategoriler.json`'da `"yukleme": "bolge"` olan kategoriler (restoran, kafe, güzellik, araç, spor salonu, eczane) açılışta yüklenmez: ilçe seçilince ya da haritada "Bu alanı tara"ya basılınca yalnızca o bölgenin kayıtları veritabanından getirilir. İl geneli seçiliyken ilçe başına kayıt sayıları gösterilir (`mekan_sayilari()`); taranan alanda 5.000'den çok kayıt varsa yakınlaşmak istenir.
- Aramada bu kategoriler sunucuda aranır (ad ve ilçe, Türkçe harf duyarsız `arama` sütunu; en çok 300 sonuç). Filtre önerilerindeki sayılar `secenek_sayilari()`'ndan gelir.
- Favorilerde, listelerde, paylaşılan listede ya da `#mekan=` bağlantısında geçen kayıtlar kimlikleriyle ayrıca getirilir.
- Yönetim sayfasında bu kategoriler listeye toplu alınmaz; ad, ilçe ya da kimlikle aranır (en çok 200 sonuç).
