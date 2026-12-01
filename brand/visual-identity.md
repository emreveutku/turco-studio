# turco.studio — Görsel Kimlik / Visual Identity

## v2 — güncel sistem / current system

> Bu bölüm geçerlidir. Aşağıdaki v1 içeriği (nar/turkuaz-sıcak kâğıt paleti, Bricolage/Instrument Sans/IBM Plex, monoline `turco.studio` logosu, analog/kaset estetiği) **yerine geçilmiştir (superseded)** ve yalnızca arşiv amaçlı tutulur. Not: sahip, v2 için önce #E63926 vurgusunu seçmiş, ardından **turkuaz vurguyu korumaya karar vermiştir**; #E63926 kullanılmıyor.

**Slogan:** Yerel DNA. Sınırsız frekans. / Local DNA. Unlimited frequency.

### Palet / Palette (kontrast WCAG 2.x)

| Token | Hex | Kullanım | Kontrast |
|---|---|---|---|
| `--bg` | #000000 | Sayfa zemini (düz siyah; grid çizilmez, doku/gradyan/grain yok) | #F5F5F3 ile 19.2:1 |
| `--surface` | #141414 | Kartlar, form, waveform klibi | #F5F5F3 ile 16.9:1 |
| `--text` | #F5F5F3 | Ana metin | 19.2:1 (bg), 16.9:1 (surface) |
| `--text-muted` | #8A8A88 | İkincil metin, ipuçları | 6.1:1 (bg), 5.3:1 (surface) |
| `--accent` | #004d4d | Dolgu: buton, kayıt noktası zemini, waveform gövdesi | Metin olarak kullanılmaz (bg üzerinde 2.2:1); üzerinde #F5F5F3 metin 8.9:1 |
| `--accent-light` | #3aa6a6 | Vurgu metni, ince çizgi, ikon, hata, hover, #004d4d buton kenarlığı | 7.2:1 (bg), 6.3:1 (surface) |
| `--line` / `--line-strong` | #262626 / #3a3a39 | 1 px çizgiler | dekoratif |
| `--field-border` | #6F6F6D | Form alanı kenarlığı | 3.7:1 (surface), UI >= 3:1 |

Butonlar: #004d4d dolgu + 1 px #3aa6a6 kenarlık + #F5F5F3 etiket (8.9:1). Hover: #F5F5F3 zemin, #000000 metin (19:1). Form hataları: #3aa6a6 + "!" ikonu + sol kenar çubuğu (yalnızca renge bağlı değil). Vurgu değişkenleri CSS'te `--accent` / `--accent-light`; tek yerden değiştirilir.

### Tipografi / Typography
- **Başlıklar:** Space Grotesk (600-700), sıkı iz (-0.03 ila -0.045em), satır yüksekliği ~0.95-1.05. Hero h1 büyük ve sıkı.
- **Arayüz ve gövde:** Inter (400-600).
- **Etiketler, etiketler (tag), bölüm numaraları, "rec", mono ayrıntılar:** JetBrains Mono, **her zaman küçük harf** (`text-transform: lowercase`; Türkçe için `lang` doğru olduğundan İ/I doğru eşlenir).
- Google Fonts, latin-ext (Türkçe karakterler) dahil. Hizalama: sola dayalı, sağı düzensiz; ortalama yok.

### Izgara ve stil / Grid & style
- İsviçre/Uluslararası tipografik ızgara: masaüstünde **12 sütun** (görünür sütun kılavuzları, arka planda %2 doluluk + 1 px kenar), mobilde **4 sütun**. Container 1280 px, boşluk 24 px (mobil 16 px).
- Bölümler 1 px üst çizgiyle başlar; numaralar mono: `01 Mekan`, `02 Ne yapıyoruz`, `03 Demo gönder`. Numara sütun 1-2, başlık sütun 3-12.
- İçerik gerektiğinde #141414 kartlarda (oda kartları, form). Köşe yarıçapı 4 px (klip 8 px). Bol boşluk.
- Hareket küçük: reveal, vurgu hover'ları (çizgi uzaması, renk), playhead. `prefers-reduced-motion` altında hepsi kapanır. Analog/retro öğe yok (plak, kaset makarası, grain kaldırıldı).
- Hero görseli: DAW tarzı ses klibi (yuvarlak köşeli dikdörtgen, ince başlık şeridi, simetrik dolgulu dalga formu #3aa6a6 tepeler / #004d4d gövde, orta çizgi, yavaş ilerleyen playhead). `_build_site.py` içinde sabit tohumla üretilir, dekoratif (`aria-hidden`).

### Logo v2
Kemerli (yukarı bombeli simetrik bir daire yayı üzerinde, her harf teğete döndürülmüş) yüksek kontrastlı **Bodoni Moda** (SIL OFL 1.1; Google Fonts `ofl/bodonimoda`) büyük harf **TURCO** kelime işareti. Harfler fontun gerçek konturlarıdır (variable font, statik örnek: **wght 700, opsz 96**; nav varyantı wght 700 / opsz 28 ile kıl çizgileri küçük boyutta kalınlaşır; favicon T'si wght 800 / opsz 14). Tüm harfler aynı cap-height'ta; yay yarıçapı 15 cap-height, T ve O merkezleri tepe noktasına göre aynalıdır. Harf aralıkları advance değil kontur kutuları arasından, çiftlere göre optik ayarlıdır (T-U net ayrık). Sağ alt boşlukta küçük, monoline geometrik **studio** (turkuaz; nav varyantında daha büyük ve kalın). Harfler yol (path) olarak çizilmiştir, yüklü font gerekmez; oluşturucu: `brand/logo/_build_logo_v2.py`, font kopyası ve lisansı: `brand/fonts/` (BodoniModa.ttf, OFL.txt).

| Dosya | Kullanım |
|---|---|
| `brand/logo/turco-logo-v2.svg` (site: `assets/turco-logo.svg`) | Koyu zemin: TURCO #F5F5F3, studio #3aa6a6 |
| `brand/logo/turco-logo-v2-dark.svg` (site: `assets/turco-logo-dark.svg`) | Açık zemin: TURCO #0A0A0A, studio #004d4d |
| `brand/logo/turco-logo-v2-nav.svg` (site: `assets/turco-logo-nav.svg`) | Koyu zeminde nav için kompakt sürüm (daha kalın kıl çizgisi, büyük studio) |
| `brand/logo/favicon-v2.svg` (site: `assets/favicon.svg`) | #0A0A0A yuvarlatılmış kare içinde Bodoni Moda T (wght 800) + turkuaz nokta |

Kullanım: nav'da küçük (112 px genişlik, altı kullanılmaz), hero'da büyük (en fazla 520 px), footer'da 360 px. Koruma alanı: harf yüksekliğinin yarısı. Döndürme, esnetme, farklı renk, gölge yok.

---

## v1 (superseded / yerine geçildi)

## 1. Logo konsepti / Logo concept

**TR.** Logo, `turco.studio` kelimesinin küçük harfli, tek çizgi kalınlıklı (monoline) geometrik bir yazılışıdır. Tüm harfler yalnızca daire yayları ve düz çizgilerden kurulur; kurulu bir fonta bağımlı değildir (hepsi SVG geometrisi). Harflerin "açık" uçları (u, c, s, t'nin kıvrık ayağı) bir bant kafasının/oluğun yarım dönüşünü hatırlatır. Nokta, ismin parçası olan `.` işaretidir ve tek vurgu rengiyle (nar) dolu bir daire olarak çizilir: kayıt (REC) düğmesi, vinil merkezindeki delik, VU ibresi. Yani "nokta" aynı anda alan adı, durak ve "kayıt başladı" işaretidir. Monogram `t.`: t'nin kıvrık ayağı doğrudan noktaya doğru uzanır, bir iğnenin plağa ya da bandın kafaya inmesi gibi.

**EN.** The wordmark is lowercase, monoline and geometric, built only from circular arcs and straight strokes, so it needs no installed font. The "." is a filled circle in the single accent color: a record button, a vinyl spindle hole, a VU needle. The monogram `t.` lets the curved foot of the t reach toward the dot. No tulips, evil eyes, headphones or generic waveforms.

Dosyalar / Files (`brand/logo/`):

| Dosya | Kullanım |
|---|---|
| `turco-logo-primary.svg` | Ana logo. Harfler `currentColor` (varsayılan off-white), nokta nar. Koyu zeminde varsayılan; CSS `color` ile uyarlanabilir |
| `turco-logo-light.svg` | Koyu zemin için: off-white harf + nar nokta |
| `turco-logo-dark.svg` | Açık zemin için: gece harf + koyu nar (#B5361E) nokta |
| `turco-logo-mono.svg` | Tek renk, hepsi `currentColor` (baskı, kabartma, damga, fax) |
| `turco-mark.svg` | Monogram/ikon, 100×100, yuvarlatılmış kare (sosyal avatar, uygulama ikonu) |
| `favicon.svg` | 32×32, kalın çizgili sadeleştirilmiş `t.`; 16 px'te okunur |

Not: favicon ve mark kendi koyu zeminini taşır; zemini olmayan sürüm için ana logoyu kullanın.

## 2. Koruma alanı ve minimum boyut / Clear space & minimum size

- **Koruma alanı:** logonun her yönünde en az wordmark yüksekliğinin yarısı (0.5H); pratikte nar noktanın çapının yaklaşık 3 katı.
- **Monogram:** kenarlarda kare genişliğinin %15'i.
- **Minimum boyut:** wordmark ekranda **96 px genişlik** (baskıda 25 mm); altında yalnızca `favicon.svg`/monogram kullanın. Monogram **16 px**'e kadar, favicon 16 px'te test edilmiştir.
- Wordmark'ı dikey/yan yana başka logoyla dizerken aralık en az 1H.

## 3. Yanlış kullanım / Misuse

1. Logoyu gerdirmeyin, eğmeyin, döndürmeyin.
2. Harfleri bir fontla yeniden yazmayın; yalnızca verilen SVG'ler.
3. Nokta rengini nar dışında değiştirmeyin (tek renkte hepsi tek renk olur: `mono`).
4. Nar noktayı nar zemin üzerine koymayın; kontrast kaybolur.
5. Düşük kontrastlı fotoğraf üzerine gölge/parlama ekleyerek koymayın; fotoğrafa koyacaksanız `light` + koyu scrim.
6. Dış çizgi, gradyan, 3D, neon etkisi eklemeyin.
7. Büyük harfe çevirmeyin: marka her yerde küçük harfle **turco.studio**.
8. `.studio` kısmını ayırıp ikiye bölmeyin, noktayı atmayın.

## 4. Renk paleti / Color palette

Koyu zemin, sıcak off-white, tek vurgu: **turkuaz** (`#004d4d`, derin petrol yeşili); iki yardımcı nötr: grafit yüzey ve toprak grisi.

| İsim | HEX | RGB | Oran | Kullanım |
|---|---|---|---|---|
| **Gece** (night) | `#0F0D0C` | 15, 13, 12 | **%55** | Ana zemin, metin (açık zeminde) |
| **Kâğıt** (paper) | `#F1EADC` | 241, 234, 220 | **%25** | Metin (koyu zeminde), açık bölümler |
| **Grafit** (graphite) | `#1B1815` | 27, 24, 21 | **%10** | Kart/yüzey, bölüm zemini |
| **Pus** (dust) | `#A39A8C` | 163, 154, 140 | **%7** | İkincil metin, etiketler, çizgiler |
| **Turkuaz** (deep teal) | `#004d4d` | 0, 77, 77 | **%3** | Tek vurgu, dolgu olarak: nokta, buton, REC, makara merkezi. Koyu zeminde metin/ince çizgi için kullanmayın |
| Turkuaz Açık (`--turkuaz-light`) | `#3aa6a6` | 58, 166, 166 | yardımcı | Koyu zeminde turkuazın metin, ince çizgi, ikon, odak ve hata durumu tonu |
| Çizgi (line) | `#2C2723` | 44, 39, 35 | yardımcı | Koyu zeminde ince ayırıcılar |

Kural: turkuaz bir ekranda en fazla birkaç küçük öğede görünür. Dolgu `#004d4d`; koyu zemindeki metin ve ince çizgilerde `#3aa6a6`. Hata mesajı artık kırmızı değildir: Turkuaz Açık + ikon.

### WCAG 2.1 kontrast oranları (hesaplanmış)

| Ön plan / Zemin | Oran | Sonuç |
|---|---|---|
| Kâğıt / Gece | **16.2:1** | AAA (tüm metin) |
| Kâğıt / Grafit | **14.8:1** | AAA |
| Pus / Gece | **7.0:1** | AAA |
| Pus / Grafit | **6.4:1** | AA (normal metin) |
| Turkuaz Açık / Gece | **6.6:1** | AA (normal metin) |
| Turkuaz Açık / Grafit | **6.1:1** | AA (normal metin) |
| Kâğıt / Turkuaz (buton metni) | **8.1:1** | AAA |
| Turkuaz / Gece | **2.0:1** | Yalnızca dolgu (içinde Kâğıt metin varsa); koyu zeminde metin/ince çizgi olarak BAŞARISIZ |
| Turkuaz / Grafit | **1.8:1** | Yalnızca dolgu; metin/çizgi için Turkuaz Açık kullanın |
| Gece / Kâğıt | **16.2:1** | AAA |
| Turkuaz / Kâğıt | **8.1:1** | AAA (açık zeminde metin ve nokta) |
| Pus / Kâğıt | **2.3:1** | BAŞARISIZ; açık zeminde kullanmayın |

## 5. Tipografi / Typography (Google Fonts)

| Rol | Font | Ağırlıklar | Not |
|---|---|---|---|
| **Display** | **Bricolage Grotesque** | 500, 700, 800 | Başlıklar, sıcak/hafif tuhaf grotesk; küçük harf başlıklar. Türkçe karakterleri (ğ ş ı İ ö ü ç) tam destekler |
| **Metin** | **Instrument Sans** | 400, 500, 600 | Gövde, UI, form |
| **Mono** | **IBM Plex Mono** | 400, 500 | Teknik detaylar: ekipman, BPM, kanal, etiketler; analog kayıt formu hissi |

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=IBM+Plex+Mono:wght@400;500&family=Instrument+Sans:wght@400;500;600&display=swap" rel="stylesheet">
```

**Ölçek (1.25 oranı, fluid):** xs 12 / sm 14 / base 17 / lg 21 / xl 26 / 2xl 33 / 3xl 44 / 4xl 60 / 5xl 84 px. Gövde satır yüksekliği 1.6, başlık 1.05 – 1.15, başlık harf aralığı −0.02em, mono etiketler büyük harf yerine küçük harf, +0.04em. Satır uzunluğu 60–68 karakter.

## 6. Izgara ve boşluk / Grid & spacing

- 12 sütunlu ızgara, maksimum içerik genişliği **1200 px**, gutter 24 px (mobilde 4 sütun, 16 px kenar boşluğu).
- 8 px taban birimi; boşluk ölçeği: 4, 8, 12, 16, 24, 32, 48, 64, 96, 144.
- Bölümler arası dikey ritim 96–144 px; bol boşluk, tek odak. Asimetrik yerleşim (metin 7 sütun, görsel 5 sütun).
- İnce 1 px çizgiler (Çizgi rengi) ile bölümler: miksaj masası etiket şeridi gibi.
- Köşe yarıçapı: küçük 4 px, kart 12 px; mark ve ikon kutusu yuvarlatılmış kare (%22).

## 7. Fotoğraf yönü / Photography direction

- **Gerçek mekân, gerçek insan.** Stok yok. Mikrofon, tel, preamp, bant makinesi, halı, tahta duvar; emek ve zanaat.
- **Işık:** düşük anahtar, sıcak tungsten kaynak (lamba, VU aydınlatması), gölgeler gerçekten siyah; vurgu olarak kırmızı/nar pratik ışık (REC lambası) kullanılabilir.
- **Kadraj:** yakın plan detaylar (düğme, kablo, parmak) + geniş oda; ortada değil, kenarda kompozisyon; hareket bulanıklığına izin.
- **Renk:** sıcak, hafif düşük doygunluk, hafif film greni; mavi/soğuk renk tonu yok.
- **İnsanlar:** çalışırken, dinlerken; poz vermiş gülümseme yok. Sanatçı portrelerinde tek ışık, doğrudan bakış.
- **Metin üstü:** gece rengi scrim (%50–70) üstüne Kâğıt metin.
- Yapma: aşırı retuş, HDR, neon cyberpunk, kulaklıklı silüet, dalga formu kliş görselleri.

## 8. İkonografi / Iconography

- Çizgi ikonlar: 24×24 ızgara, **1.75 px** sabit çizgi, butt uçlar, geometrik (logo diliyle aynı: daire yayı + düz çizgi). Dolgu yok; aktif durumda tek nar nokta.
- Referans nesneler: bant makarası, fader, potansiyometre, jack, VU ibresi. Her ikon bir "nokta" detayı taşıyabilir; ama sınırlı.
- İkon rengi Kâğıt (koyu zeminde) / Gece (açık zeminde); vurgu yalnızca nar noktada.
- Emoji yok.

## 9. Hareket / Motion

- **Hafif, analog, yavaş.** Süre 240–600 ms; easing `cubic-bezier(.22,.61,.36,1)` (yumuşak çıkış), asla zıplama/elastik.
- Ana motif: nar noktanın **nabız gibi** (REC) çok hafif ışıması (opacity 1 → .55, 2.4 s); bir VU ibresi gibi hızlı yükselip yavaş düşen geçişler.
- Bölüm girişleri: 12 px aşağıdan yumuşak belirme + opacity; stagger 60 ms.
- Hafif film greni arka planda sabit (SVG noise, %4 opaklık) — isteğe bağlı.
- `prefers-reduced-motion: reduce` altında tüm animasyonlar kapatılır (nabız dahil).

## 10. CSS özel özellikleri / CSS custom properties

```css
:root {
  /* color */
  --night: #0F0D0C;
  --graphite: #1B1815;
  --line: #2C2723;
  --paper: #F1EADC;
  --dust: #A39A8C;
  --turkuaz: #004d4d;       /* tek vurgu; dolgu (buton, nokta, REC) */
  --turkuaz-light: #3aa6a6; /* koyu zeminde metin, ince çizgi, ikon, odak */

  --bg: var(--night);
  --surface: var(--graphite);
  --text: var(--paper);
  --text-muted: var(--dust);
  --accent: var(--turkuaz);

  /* fonts */
  --font-display: "Bricolage Grotesque", "Helvetica Neue", Arial, sans-serif;
  --font-text: "Instrument Sans", "Helvetica Neue", Arial, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, "SFMono-Regular", Menlo, monospace;

  /* type scale (1.25) */
  --fs-xs: 0.75rem;     /* 12 */
  --fs-sm: 0.875rem;    /* 14 */
  --fs-base: 1.0625rem; /* 17 */
  --fs-lg: 1.3125rem;   /* 21 */
  --fs-xl: 1.625rem;    /* 26 */
  --fs-2xl: clamp(1.75rem, 1.4rem + 1.4vw, 2.0625rem);  /* ~33 */
  --fs-3xl: clamp(2.125rem, 1.6rem + 2.2vw, 2.75rem);   /* ~44 */
  --fs-4xl: clamp(2.75rem, 1.9rem + 3.6vw, 3.75rem);    /* ~60 */
  --fs-5xl: clamp(3.25rem, 2rem + 5.4vw, 5.25rem);      /* ~84 */
  --lh-body: 1.6;
  --lh-head: 1.08;
  --tracking-head: -0.02em;
  --tracking-mono: 0.04em;

  /* spacing (8px base) */
  --space-1: 4px;  --space-2: 8px;  --space-3: 12px; --space-4: 16px;
  --space-5: 24px; --space-6: 32px; --space-7: 48px; --space-8: 64px;
  --space-9: 96px; --space-10: 144px;

  /* layout */
  --container: 1200px;
  --gutter: 24px;
  --radius-sm: 4px;
  --radius-md: 12px;

  /* motion */
  --ease: cubic-bezier(.22, .61, .36, 1);
  --dur-fast: 240ms;
  --dur-base: 400ms;
  --dur-slow: 600ms;
}
@media (prefers-reduced-motion: reduce) {
  :root { --dur-fast: 0ms; --dur-base: 0ms; --dur-slow: 0ms; }
}
```
