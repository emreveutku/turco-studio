# turco.studio — Randevu sistemi kurulumu (Google Takvim + Apps Script)

Sonuç: Sitedeki randevu talepleri otomatik olarak Google Takvim'inde gri bir **TALEP — ad — telefon** etkinliği olur ve sana mail gelir. Onaylayınca etkinlik adındaki "TALEP" yazısını silersin, site o günü kendiliğinden **dolu** gösterir. Artık `booked.json` ile uğraşmak yok.

Toplam süre: yaklaşık 15 dakika. Hepsini **omersafatrzgl@gmail.com** hesabıyla yap.

---

## 1) Yeni bir takvim oluştur
1. Bilgisayardan [calendar.google.com](https://calendar.google.com) adresini aç.
2. Sol tarafta **Diğer takvimler** yanındaki **+** işaretine tıkla → **Yeni takvim oluştur**.
3. Ad: `turco.studio Randevular` → **Takvim oluştur**.
4. Sol listede bu takvimin üzerine gel → **⋮** (üç nokta) → **Ayarlar ve paylaşım**.
5. Sayfada aşağı in → **Takvimi entegre et** bölümünde **Takvim kimliği**'ni bul (`...@group.calendar.google.com` ile biter) → seç ve **kopyala**. Bir yere not et.
6. **Önemli:** "Erişim izinleri" bölümünde **"Herkese açık olarak yayınla" kutusu işaretli OLMASIN.** Takvimi kimseyle paylaşma; içinde müşteri isimleri ve telefonları var.
7. Telefonundaki Google Takvim uygulamasında bu takvimin görünür olduğundan emin ol (Menü → takvim listesinde işaretli olsun).

## 2) Script'i oluştur
1. [script.google.com](https://script.google.com) → **Yeni proje**.
2. Sol üstte "Başlıksız proje" yazısına tıkla, adı `turco.studio randevu` yap.
3. Ortadaki `Code.gs` dosyasındaki her şeyi sil. Bu klasördeki `apps-script/Code.gs` dosyasının **tüm içeriğini** kopyalayıp yapıştır.
4. En üstte şu iki satırı doldur:
   - `CALENDAR_ID`: 1. adımda kopyaladığın kimlik (tırnakların içine).
   - `OWNER_EMAIL`: talep mailinin geleceği adres (hazır: `omersafatrzgl@gmail.com`).
5. **Dosyayı kaydet** (disket simgesi veya Cmd/Ctrl + S).
6. Sol menüde **Proje ayarları** (dişli) → **Saat dilimi** `Europe/Istanbul` (GMT+03:00) olsun; değilse değiştir.

## 3) İzinleri ver (bir kez)
1. Üstteki fonksiyon seçiciden **testSetup**'ı seç → **Çalıştır**.
2. "Yetkilendirme gerekli" çıkar → **İzinleri incele** → hesabını seç.
3. **"Google bu uygulamayı doğrulamadı"** uyarısı çıkacak. Bu normal: script'i sen kopyaladın, Google'a yayınlamadın. **Gelişmiş** → **turco.studio randevu (güvenli değil) sayfasına git** → **İzin ver**.
4. Altta **Yürütme günlüğü**'nde `Takvim bulundu: turco.studio Randevular` yazmalı. Yazmıyorsa `CALENDAR_ID` yanlıştır.

## 4) Web uygulaması olarak yayınla
1. Sağ üstte **Dağıt** → **Yeni dağıtım**.
2. Dişli simgesi (Tür seç) → **Web uygulaması**.
3. **Yürütme kimliği:** `Ben` (omersafatrzgl@gmail.com).
4. **Erişimi olanlar:** `Herkes`.
5. **Dağıt** → (gerekirse yine izin ver) → **Web uygulaması URL'si**'ni kopyala (`https://script.google.com/macros/s/.../exec`).
6. Tarayıcıda bu URL'yi aç: `{"ok":true,"booked":[],...}` görmelisin.

## 5) Siteye bağla
1. `site/js/main.js` dosyasını aç, en üstte şunu bul:
   `const BOOKING_API_URL = 'YOUR_APPS_SCRIPT_WEB_APP_URL';`
2. Tırnak içine 4. adımdaki URL'yi yapıştır.
3. Siteyi yeniden yayınla.

## 6) Test et
1. Siteden kendi bilgilerinle bir talep gönder.
2. Takvimde o güne gri bir **TALEP — ad — telefon** etkinliği düşmeli, mail gelmeli (spam'e de bak).
3. Sayfayı yenile: o gün takvimde küçük bir turkuaz nokta ("talep var") ile görünür.
4. Takvim uygulamasında etkinliğin adından **TALEP**'i sil (örn. `ONAY — Ad Soyad`). Yaklaşık 1 dakika içinde site o günü **dolu** gösterir (önbellek yüzünden).
5. Testi bitirince etkinliği sil.

---

## Günlük kullanım
- **Talep geldi:** Mail gelir, talep sahibini ara.
- **Onay:** Google Takvim uygulamasında etkinliğe dokun → düzenle → başlıktan `TALEP` kelimesini sil (örn. `ONAY — Ad Soyad`). Site o günü dolu gösterir. Bir gün için yalnızca bir onaylı etkinlik olsun.
- **Ret:** Etkinliği sil. Gün tekrar boşalır.
- **Bir günü kapatmak** (tatil, bakım): O güne tüm gün bir etkinlik ekle, adı `KAPALI` ile başlasın (örn. `KAPALI — bakım`). Sitede "stüdyo kapalı" görünür.
- **Sabit kapalı hafta günleri** (örn. her Pazar): `Code.gs` içindeki `CLOSED_WEEKDAYS` ve `main.js` içindeki `CLOSED_WEEKDAYS` ikisini de aynı yap (0 = Pazar ... 6 = Cumartesi).
- **Script'i güncellersen:** Kodu değiştirip kaydet → **Dağıt** → **Dağıtımları yönet** → kalem simgesi (Düzenle) → **Sürüm: Yeni sürüm** → **Dağıt**. URL aynı kalır; siteyi değiştirmen gerekmez. (Her seferinde "Yeni dağıtım" yaparsan URL değişir, kaçın.)

## Kotalar ve sınırlar
- Ücretsiz Gmail hesabında **MailApp günde ~100 mail** gönderir. Bu sistem talep başına 1 mail kullanır; yeterlidir. Kalan kotayı `testSetup` günlüğünde görürsün.
- Script ayrıca telefon başına günde en fazla 3 talep, toplamda saatte 30 talep kabul eder; aşılırsa site "çok fazla talep" der.
- Doluluk bilgisi 60 saniye önbelleğe alınır; takvimdeki değişiklik sitede ~1 dk içinde görünür.
- Herkese açık GET adresi yalnızca tarihleri verir; isim ve telefon asla dışarı çıkmaz.

## Sorun giderme
- **Sitede "doluluk bilgisi yüklenemedi" notu:** `BOOKING_API_URL` yanlış ya da dağıtım "Herkes" erişimli değil. 4. adımı kontrol et. Talepler yine de kabul edilir.
- **Talep gönderince hata:** Script'te **Yürütmeler** (saat simgesi) sayfasında hata var mı bak. `CALENDAR_ID` yanlış olabilir.
- **Takvimde etkinlik var, mail yok:** Spam klasörü; ya da günlük mail kotası dolmuş olabilir.
- **Etkinlik bir gün kaymış:** Proje ayarları → saat dilimi `Europe/Istanbul` olmalı.
- **Kod değiştirdim ama site eskisi gibi:** "Yeni sürüm" ile yeniden dağıtmayı unuttun (bkz. Günlük kullanım).
- **Gün dolu görünmüyor:** Etkinlik tüm gün (all-day) olmalı ve başlığı `TALEP` ya da `KAPALI` ile **başlamamalı**; doğru takvimde olduğundan emin ol.
- **Hukuki:** Tam KVKK Aydınlatma Metni hâlâ yapılacaklar listesinde; sitedeki onay metni verilerin Google Takvim'de saklandığını belirtir.
