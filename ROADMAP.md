# turco.studio — Yol Haritası

Müzik prodüksiyon şirketi. Kapsam: marka (strateji, dil, logo, görsel kimlik) + tek sayfalık web sitesi
(mekan tanıtımı, marka dili, demo gönderme formu).

## Faz 0 — Brief (tamamlandı)
- Ortak yaratıcı brief: `brand/BRIEF.md`
- Teknik karar: statik HTML/CSS/JS, build adımı yok (repo'daki portfolyo ile aynı yaklaşım)

## Faz 1 — Marka (paralel, 2 Sonnet ajanı)
| İş | Çıktı |
|---|---|
| **1A. Marka stratejisi & dil** | `brand/brand-strategy.md` — konumlandırma, misyon, değerler, kişilik, ses tonu (yap/yapma), slogan önerileri, örnek metinler (TR + EN), site metinlerinin tamamı |
| **1B. Logo & görsel kimlik** | `brand/logo/*.svg` (ana logo, monogram/ikon, açık/koyu varyant, favicon), `brand/visual-identity.md` (renk paleti, tipografi, grid, ikon/foto dili), `brand/brand-board.html` (tek sayfalık marka panosu) |

## Faz 2 — Web sitesi (1 Sonnet ajanı, Faz 1 çıktılarını kullanır)
Tek sayfa, TR (varsayılan) + EN:
1. **Hero** — logo, slogan, kısa vaat
2. **Manifesto / marka dili** — biz kimiz, nasıl çalışırız
3. **Mekan** — stüdyo odaları, ekipman listesi, fotoğraf galerisi (şimdilik yer tutucu), konum
4. **Ne yapıyoruz** — prodüksiyon, kayıt, mix/mastering, sanatçı geliştirme
5. **Demo gönder** — form: ad/sanatçı adı, e-posta, şehir, tür, link (SoundCloud/Drive/Spotify), kısa not, KVKK onayı; doğrulama + başarı durumu. Gönderim Formspree uç noktasına (yer tutucu ID)
6. **Footer** — iletişim, sosyal medya

Teknik: responsive, erişilebilir, SEO meta + Open Graph, favicon, hafif animasyon, `prefers-reduced-motion`.

## Faz 3 — Kontrol & yayın
- Tarayıcıda önizleme (masaüstü + mobil), form doğrulama testi
- Senden gerekenler: gerçek mekan fotoğrafları, adres, ekipman listesi, sosyal hesaplar, Formspree ID (veya başka form servisi)
- Yayın: GitHub Pages / Netlify + `turco.studio` domain DNS ayarı

## Randevu sistemi (Google Takvim)
Randevu talepleri Google Apps Script üzerinden Google Takvim'e düşer, doluluk siteye takvimden gelir. Kurulum: `apps-script/KURULUM.md` (kod: `apps-script/Code.gs`). Sahibe kalanlar: kurulumu yapıp `main.js` içine `BOOKING_API_URL` yazmak; tam KVKK Aydınlatma Metni.
