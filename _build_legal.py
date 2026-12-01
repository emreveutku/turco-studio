# builds the legal pages: site/kvkk, site/gizlilik, site/en/privacy-notice, site/en/privacy
# run: python3 _build_legal.py   (also run automatically at the end of _build_site.py)
# [köşeli parantez] = sahibinin doldurması gereken yer tutucu
import os, re, html
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'site') + '/'
EMAIL = 'omersafatrzgl@gmail.com'
UPDATED = {'tr': '2 Aralık 2026', 'en': '2 December 2026'}
CONTROLLER = {'tr': '[Veri sorumlusunun adı soyadı / ticari unvanı]', 'en': '[Name / trade name of the data controller]'}
ADDRESS = {'tr': '[açık adres], Küçükçekmece, İstanbul', 'en': '[full address], Küçükçekmece, Istanbul'}
MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'

def t(s):
    # [x] -> placeholder span; {mail} -> mail link; **x** -> strong
    s = html.escape(s, quote=False)
    s = re.sub(r'\[([^\]]+)\]', r'<span class="ph">[\1]</span>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return s.replace('{mail}', MAIL)

# each section: (heading, [paragraph | list])
KVKK_TR = dict(
 title='KVKK Aydınlatma Metni', path='kvkk/',
 lead="6698 sayılı Kişisel Verilerin Korunması Kanunu (KVKK) m.10 uyarınca, kişisel verilerini nasıl işlediğimizi kısaca anlatıyoruz.",
 sections=[
  ('Veri sorumlusu', [f"{CONTROLLER['tr']} (turco.studio), {ADDRESS['tr']}. İletişim: {{mail}}"]),
  ('Hangi verileri işliyoruz', [[
    "**Demo formu:** Instagram kullanıcı adı ve mahlas. İstersen e-posta, şehir, tür, müzik linki, not ve maile eklediğin ses dosyası. Form bir şey göndermez; bilgiler kendi e-posta uygulamandan bize mail olarak gelir.",
    "**Randevu formu:** ad soyad, telefon ve seçtiğin tarih. İstersen Instagram, sanatçı adı, amaç ve not.",
    "**E-posta:** bize yazarsan e-posta adresin ve mesajın.",
    "**Site ziyareti:** IP adresi ve tarayıcı bilgisi, barındırma ve yazı tipi sağlayıcılarının sunucu kayıtlarında teknik olarak tutulur. Biz bu kayıtlara erişmiyoruz."]]),
  ('Neden işliyoruz, hukuki sebebi ne', [[
    "Demolarını dinlemek, değerlendirmek ve beğendiklerimizle iletişime geçmek: meşru menfaat (m.5/2-f).",
    "Randevu talebini almak, seni arayıp teyit etmek ve randevuyu yürütmek: sözleşmenin kurulması ve ifası (m.5/2-c).",
    "Yasal yükümlülükler (ör. fatura ve muhasebe): m.5/2-ç.",
    "Siteyi güvenli çalıştırmak: meşru menfaat (m.5/2-f)."]]),
  ('Nasıl topluyoruz', ["Sitedeki formlar ve e-posta yoluyla, elektronik ortamda, doğrudan senden."]),
  ('Kimlerle paylaşıyoruz', [
    "Verilerini satmıyor, reklam ya da pazarlama için kimseyle paylaşmıyoruz. Yalnızca işi yürütmek için kullandığımız şu hizmet sağlayıcılara aktarılır. Sunucuları yurt dışındadır (ABD):",
    ["**Google LLC** (Google Takvim, Gmail, Apps Script): randevu talepleri ve e-postalar",
     "**GitHub, Inc.:** sitenin barındırılması",
     "**Google Fonts:** sitedeki yazı tipleri"],
    "Yurt dışına aktarım KVKK m.9 kapsamında yapılır. Formdaki onay kutusunu işaretleyerek ya da bize e-posta göndererek bu aktarıma açık rıza vermiş olursun. Kanunen zorunlu olduğunda verilerin yetkili kamu kurumlarıyla da paylaşılabilir."]),
  ('Ne kadar saklıyoruz', [[
    "Demolar: 1 yıl, sonra silinir.",
    "Randevu talepleri: onaylanmayanlar 30 gün içinde, gerçekleşen randevular 1 yıl sonra silinir. Fatura kesildiyse ilgili kayıtlar yasal süre boyunca (10 yıl) saklanır.",
    "E-postalar: en fazla 2 yıl."]]),
  ('Hakların', [
    "KVKK m.11 uyarınca şunları isteyebilirsin:",
    ["Verilerinin işlenip işlenmediğini ve işlendiyse bilgisini öğrenmek",
     "İşlenme amacını ve amaca uygun kullanılıp kullanılmadığını öğrenmek",
     "Yurt içinde veya yurt dışında kimlere aktarıldığını öğrenmek",
     "Eksik ya da yanlış verilerin düzeltilmesini, silinmesini veya yok edilmesini istemek ve bunun aktarılan kişilere bildirilmesini istemek",
     "Yalnızca otomatik sistemlerle analiz edilmesi sonucu aleyhine bir sonuç çıkmasına itiraz etmek",
     "Kanuna aykırı işleme nedeniyle zarara uğradıysan zararın giderilmesini istemek"]]),
  ('Nasıl başvurursun', [
    "Adını, iletişim bilgini ve talebini yazarak {mail} adresine e-posta gönder. Ya da yukarıdaki adrese yazılı olarak başvur. Kimliğini doğrulayabilmemiz için formda veya bize yazarken kullandığın e-posta ya da telefonu belirt.",
    "En geç 30 gün içinde ücretsiz yanıt veririz. Yanıtımızdan memnun kalmazsan Kişisel Verileri Koruma Kurulu'na şikâyette bulunabilirsin."]),
 ])

KVKK_EN = dict(
 title='Privacy Notice (KVKK)', path='en/privacy-notice/',
 lead="Under Article 10 of Turkey's Personal Data Protection Law No. 6698 (KVKK), here is a short summary of how we handle your personal data.",
 sections=[
  ('Data controller', [f"{CONTROLLER['en']} (turco.studio), {ADDRESS['en']}. Contact: {{mail}}"]),
  ('What we collect', [[
    "**Demo form:** Instagram handle and artist name. Optionally email, city, genre, music link, a note and the audio file you attach. The form sends nothing itself; your details reach us as an email from your own email app.",
    "**Booking form:** full name, phone and the date you pick. Optionally Instagram, artist name, purpose and a note.",
    "**Email:** your address and message, if you write to us.",
    "**Visiting the site:** your IP address and browser details are kept technically in the server logs of our hosting and font providers. We don't access these logs."]]),
  ('Why, and on what legal basis', [[
    "To listen to and review your demo and contact the ones we like: legitimate interest (Art. 5/2-f).",
    "To receive your booking request, call you to confirm it and run the session: entering into and performing a contract (Art. 5/2-c).",
    "Legal obligations (e.g. invoicing and accounting): Art. 5/2-ç.",
    "Keeping the site secure: legitimate interest (Art. 5/2-f)."]]),
  ('How we collect it', ["Electronically, directly from you, through the forms on this site and by email."]),
  ('Who we share it with', [
    "We don't sell your data or share it for advertising or marketing. It goes only to the service providers we use to do the work. Their servers are abroad (USA):",
    ["**Google LLC** (Google Calendar, Gmail, Apps Script): booking requests and email",
     "**GitHub, Inc.:** hosting this site",
     "**Google Fonts:** the site's typefaces"],
    "Transfers abroad are made under Art. 9 KVKK. By ticking the consent box on a form or emailing us, you give explicit consent to this transfer. Where the law requires it, data may also be shared with competent public authorities."]),
  ('How long we keep it', [[
    "Demos: 1 year, then deleted.",
    "Booking requests: deleted within 30 days if not confirmed; completed bookings are deleted after 1 year. If an invoice was issued, the related records are kept for the legal period (10 years).",
    "Emails: up to 2 years."]]),
  ('Your rights', [
    "Under Art. 11 KVKK you can ask us to:",
    ["Tell you whether we process your data and give you information about it",
     "Tell you why we process it and whether it's used for that purpose",
     "Tell you who it has been transferred to, in Turkey or abroad",
     "Correct, delete or destroy incomplete or wrong data, and notify those it was transferred to",
     "Object to a result against you that comes solely from automated analysis",
     "Compensate any damage caused by unlawful processing"]]),
  ('How to apply', [
    "Email {mail} with your name, contact details and request, or write to the address above. To let us verify you, mention the email or phone you used on the form or when writing to us.",
    "We reply free of charge within 30 days. If you're not satisfied, you can complain to Turkey's Personal Data Protection Board."]),
 ])

PRIV_TR = dict(
 title='Gizlilik', path='gizlilik/',
 lead="Kısaca: seni takip etmiyoruz.",
 sections=[
  ('Çerez ve takip', [[
    "Çerez kullanmıyoruz.",
    "Analiz, reklam ya da sosyal medya takip aracı yok.",
    "Site tarayıcında hiçbir şey saklamaz."]]),
  ('Siteyi açtığında', [[
    "Site **GitHub Pages** üzerinden yayınlanır. GitHub, güvenlik için IP adresini sunucu kayıtlarında tutar.",
    "Yazı tipleri **Google Fonts**'tan yüklenir. Bu sırada IP adresin Google'a ulaşır.",
    "Randevu takvimi dolu günleri **Google Apps Script**'ten okur. Bu istekte senden hiçbir bilgi gönderilmez, yalnızca tarihler döner."]]),
  ('Formlar', ["Formlara yazdıklarını yalnızca demonu değerlendirmek ve randevunu ayarlamak için kullanırız. Ayrıntılar: [KVKK Aydınlatma Metni]."]),
  ('Dış bağlantılar', ["Instagram gibi başka sitelere giden bağlantılarda o sitenin kendi gizlilik politikası geçerlidir."]),
  ('Güvenlik', ["Site yalnızca HTTPS ile çalışır. Gelen taleplere yalnızca stüdyo erişir."]),
  ('İletişim', ["Soruların için: {mail}. Bu sayfa değişirse güncel hali burada yayınlanır."]),
 ])

PRIV_EN = dict(
 title='Privacy', path='en/privacy/',
 lead="In short: we don't track you.",
 sections=[
  ('Cookies and tracking', [[
    "We don't use cookies.",
    "No analytics, advertising or social media trackers.",
    "The site stores nothing in your browser."]]),
  ('When you open the site', [[
    "The site is hosted on **GitHub Pages**. GitHub keeps your IP address in server logs for security.",
    "Typefaces load from **Google Fonts**, so your IP address reaches Google.",
    "The booking calendar reads booked days from **Google Apps Script**. That request sends nothing about you; only dates come back."]]),
  ('Forms', ["What you type in the forms is used only to review your demo and arrange your booking. Details: [Privacy Notice (KVKK)]."]),
  ('External links', ["Links to other sites such as Instagram are covered by those sites' own privacy policies."]),
  ('Security', ["The site runs on HTTPS only. Only the studio can see incoming requests."]),
  ('Contact', ["Questions: {mail}. If this page changes, the current version is published here."]),
 ])

PAGES = {'tr': [KVKK_TR, PRIV_TR], 'en': [KVKK_EN, PRIV_EN]}
UI = {
 'tr': dict(lang='tr', home='/', home_lbl='Ana sayfa', updated='Son güncelleme', skip='İçeriğe geç', logo_alt='turco.studio ana sayfa',
            bottom='© 2026 turco.studio'),
 'en': dict(lang='en', home='/en/', home_lbl='Home', updated='Last updated', skip='Skip to content', logo_alt='turco.studio home',
            bottom='© 2026 turco.studio'),
}

def nav_dims():
    m = re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"', open(OUT + 'assets/turco-logo-nav.svg').read())
    vw, vh = float(m.group(1)), float(m.group(2)); return 96, round(96 * vh / vw)

def block(x):
    if isinstance(x, list):
        return '<ul>' + ''.join(f'<li>{t(i)}</li>' for i in x) + '</ul>'
    return f'<p>{t(x)}</p>'

def page(k, i):
    p = PAGES[k][i]; u = UI[k]; other = 'en' if k == 'tr' else 'tr'; op = PAGES[other][i]
    a = html.escape; nw, nh = nav_dims()
    cur = ' aria-current="page"'
    links = ' · '.join(f'<a href="/{q["path"]}"{cur if q is p else ""}>{a(q["title"])}</a>' for q in PAGES[k])
    body = ''.join(f'<section><h2><span class="idx">{n+1:02d}</span> {a(h)}</h2>{"".join(block(x) for x in xs)}</section>'
                   for n, (h, xs) in enumerate(p['sections']))
    # link the cross-reference placeholder in the privacy page to the KVKK page
    kv = PAGES[k][0]
    body = body.replace(f'<span class="ph">[{html.escape(kv["title"], quote=False)}]</span>', f'<a href="/{kv["path"]}">{a(kv["title"])}</a>')
    return f'''<!doctype html>
<html lang="{u['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{a(p['title'])} — turco.studio</title>
<meta name="description" content="{a(p['lead'])}">
<meta name="theme-color" content="#000000">
<meta name="color-scheme" content="dark">
<link rel="canonical" href="https://turco.studio/{p['path']}">
<link rel="alternate" hreflang="{k}" href="https://turco.studio/{p['path']}">
<link rel="alternate" hreflang="{other}" href="https://turco.studio/{op['path']}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/style.css">
</head>
<body>
<a class="skip" href="#main">{a(u['skip'])}</a>
<header class="nav">
  <div class="nav__in">
    <a class="nav__logo" href="{u['home']}" aria-label="{a(u['logo_alt'])}"><img src="/assets/turco-logo-nav.svg" alt="turco.studio" width="{nw}" height="{nh}"></a>
    <div class="nav__r">
      <a class="lang" href="/{op['path']}" hreflang="{other}" lang="{other}"><span aria-hidden="true">{k.upper()} / </span><span class="lang__o">{other.upper()}</span></a>
      <a class="btn btn--sm" href="{u['home']}">{a(u['home_lbl'])}</a>
    </div>
  </div>
</header>
<main id="main" class="legal wrap">
  <p class="lbl">{a(u['updated'])}: {UPDATED[k]}</p>
  <h1>{a(p['title'])}</h1>
  <p class="legal__lead">{t(p['lead'])}</p>
  {body}
</main>
<footer class="legal__foot wrap">
  <p>{a(u['bottom'])}</p>
  <p>{links}</p>
</footer>
</body>
</html>
'''

for k in PAGES:
    for i, p in enumerate(PAGES[k]):
        d = OUT + p['path']; os.makedirs(d, exist_ok=True)
        open(d + 'index.html', 'w').write(page(k, i))
