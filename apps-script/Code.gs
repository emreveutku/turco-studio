/**
 * turco.studio — randevu sistemi (Google Apps Script)
 * Site talebi POST eder -> Takvimde gri "TALEP — ad — telefon" etkinliği oluşur + sahibine mail gider.
 * Site doluluğu GET ile okur (yalnızca tarihler döner; isim/telefon ASLA).
 * Kurulum: KURULUM.md
 */

// ====== AYARLAR ======
var CALENDAR_ID = 'BURAYA_TAKVIM_KIMLIGI';          // Takvim ayarları → Takvimi entegre et → Takvim kimliği
var OWNER_EMAIL = 'omersafatrzgl@gmail.com';        // Talep maili buraya gelir
var TZ = 'Europe/Istanbul';
var WINDOW_MONTHS = 3;                              // bugünden kaç ay ilerisi (sitedekiyle aynı)
var PENDING_PREFIX = 'TALEP';                       // başlığı bununla başlayan etkinlik = bekleyen talep
var CLOSED_PREFIX = 'KAPALI';                       // başlığı bununla başlayan etkinlik = kapalı gün
var CLOSED_WEEKDAYS = [];                           // main.js'teki CLOSED_WEEKDAYS ile aynı olmalı (0=Pazar ... 6=Cumartesi)
// ALLOWED_ORIGIN notu: Apps Script web uygulamaları CORS başlığını kendisi yönetir ("Herkes" erişimi
// ile GET/POST tarayıcıdan okunabilir). Origin kısıtlaması yapılamaz; koruma sunucu tarafı doğrulama,
// honeypot ve hız sınırıyla sağlanır.
var CACHE_SECONDS = 60;
var MAX_PER_PHONE_PER_DAY = 3;
var MAX_PER_HOUR = 30;

// ====== GET: doluluk ======
function doGet(e) {
  try {
    var cache = CacheService.getScriptCache();
    var hit = cache.get('avail');
    if (hit) return json_(JSON.parse(hit));
    var out = availability_();
    cache.put('avail', JSON.stringify(out), CACHE_SECONDS);
    return json_(out);
  } catch (err) {
    console.error(err);
    return json_({ ok: false, code: 'server' });
  }
}

// Bugünden +WINDOW_MONTHS'a kadar tarih listeleri üretir
function availability_() {
  var cal = CalendarApp.getCalendarById(CALENDAR_ID);
  var start = new Date();
  var end = new Date(); end.setMonth(end.getMonth() + WINDOW_MONTHS); end.setDate(end.getDate() + 2);
  var booked = {}, pending = {}, closed = {};
  cal.getEvents(startOfDay_(start), end).forEach(function (ev) {
    var title = String(ev.getTitle() || '').trim().toUpperCase();
    var kind = title.indexOf(PENDING_PREFIX) === 0 ? pending : title.indexOf(CLOSED_PREFIX) === 0 ? closed : booked;
    eventDays_(ev).forEach(function (d) { kind[d] = 1; });
  });
  return {
    ok: true,
    booked: Object.keys(booked).sort(),
    pending: Object.keys(pending).sort(),
    closed: Object.keys(closed).sort(),
    generatedAt: new Date().toISOString()
  };
}

// Etkinliğin kapsadığı günler (tüm gün etkinliklerinde bitiş tarihi dahil değildir)
function eventDays_(ev) {
  var days = [];
  var s = ev.getStartTime(), e = ev.getEndTime();
  if (ev.isAllDayEvent()) {
    for (var t = new Date(s.getTime()); t < e; t = new Date(t.getTime() + 86400000)) days.push(fmt_(t));
  } else {
    days.push(fmt_(s));
  }
  return days;
}

// ====== POST: yeni talep ======
function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    var p = parseBody_(e);
    if (p._gotcha) return json_({ ok: true });                      // bot: sessizce başarılı say
    var f = clean_(p);
    if (!f) return json_({ ok: false, code: 'invalid' });

    // tarih doğrulama (İstanbul saatine göre)
    var today = fmt_(new Date());
    var tomorrow = fmt_(new Date(Date.now() + 86400000));
    var max = new Date(); max.setMonth(max.getMonth() + WINDOW_MONTHS);
    if (f.date < tomorrow || f.date > fmt_(max)) return json_({ ok: false, code: 'invalid' });
    var wd = new Date(f.date + 'T12:00:00Z').getUTCDay();
    if (CLOSED_WEEKDAYS.indexOf(wd) > -1) return json_({ ok: false, code: 'closed' });

    lock.waitLock(20000);                                           // kontrol + oluşturma tek seferde
    if (rateLimited_(f.phone)) return json_({ ok: false, code: 'rate' });

    var cal = CalendarApp.getCalendarById(CALENDAR_ID);
    var d = new Date(f.date + 'T12:00:00Z');
    var existing = cal.getEvents(new Date(d.getTime() - 36 * 3600000), new Date(d.getTime() + 36 * 3600000));
    for (var i = 0; i < existing.length; i++) {
      if (eventDays_(existing[i]).indexOf(f.date) === -1) continue;
      var title = String(existing[i].getTitle() || '').trim().toUpperCase();
      if (title.indexOf(CLOSED_PREFIX) === 0) return json_({ ok: false, code: 'closed' });
      if (title.indexOf(PENDING_PREFIX) !== 0) return json_({ ok: false, code: 'booked' });
    }

    var ev = cal.createAllDayEvent(PENDING_PREFIX + ' — ' + f.full_name + ' — ' + f.phone,
      Utilities.parseDate(f.date, TZ, 'yyyy-MM-dd'), { description: describe_(f) });
    ev.setColor(CalendarApp.EventColor.GRAY);
    CacheService.getScriptCache().remove('avail');
    notify_(f);
    return json_({ ok: true });
  } catch (err) {
    console.error(err);
    return json_({ ok: false, code: 'server' });
  } finally {
    try { lock.releaseLock(); } catch (x) {}
  }
}

// Gövde: JSON (text/plain) veya form-encoded yedek
function parseBody_(e) {
  if (e && e.postData && e.postData.contents) {
    try { var o = JSON.parse(e.postData.contents); if (o && typeof o === 'object') return o; } catch (x) {}
  }
  return (e && e.parameter) || {};
}

// Alanları temizle ve doğrula; geçersizse null
function clean_(p) {
  function s(v, max) {
    return String(v == null ? '' : v).replace(/[\u0000-\u001F\u007F]/g, ' ').replace(/\s+/g, ' ').trim().substring(0, max);
  }
  var date = s(p.date, 10);
  if (!/^\d{4}-\d{2}-\d{2}$/.test(date)) return null;
  var name = s(p.full_name, 80);
  if (name.length < 2) return null;
  var digits = String(p.phone || '').replace(/\D/g, '');
  if (digits.length < 10 || digits.length > 15) return null;
  var consent = p.consent === true || p.consent === 'true' || p.consent === 'yes' || p.consent === 'on';
  if (!consent) return null;
  var note = String(p.note == null ? '' : p.note).replace(/[\u0000-\u0009\u000B-\u001F\u007F]/g, ' ').trim().substring(0, 600);
  return {
    date: date, full_name: name, phone: (String(p.phone).trim().charAt(0) === '+' ? '+' : '') + digits,
    instagram: s(p.instagram, 40).replace(/^@+/, ''), artist_name: s(p.artist_name, 80),
    purpose: s(p.purpose, 80), note: note,
    lang: s(p.lang, 2) === 'en' ? 'en' : 'tr',
    date_readable: s(p.date_readable, 60) || date
  };
}

// Hız sınırı: telefon başına günde 3, toplam saatte 30
function rateLimited_(phone) {
  var c = CacheService.getScriptCache();
  var kp = 'rp_' + phone.replace(/\D/g, '') + '_' + fmt_(new Date());
  var kh = 'rh_' + Utilities.formatDate(new Date(), TZ, 'yyyyMMddHH');
  var np = Number(c.get(kp) || 0), nh = Number(c.get(kh) || 0);
  if (np >= MAX_PER_PHONE_PER_DAY || nh >= MAX_PER_HOUR) return true;
  c.put(kp, String(np + 1), 21600);                                 // önbellek en fazla 6 saat tutar
  c.put(kh, String(nh + 1), 3600);
  return false;
}

function describe_(f) {
  return [
    'Tarih: ' + f.date + ' (' + f.date_readable + ')',
    'Ad soyad: ' + f.full_name,
    'Telefon: ' + f.phone,
    'Instagram: ' + (f.instagram ? '@' + f.instagram : '-'),
    'Sanatçı adı: ' + (f.artist_name || '-'),
    'Amaç: ' + (f.purpose || '-'),
    'Not: ' + (f.note || '-'),
    'Gönderim: ' + Utilities.formatDate(new Date(), TZ, 'yyyy-MM-dd HH:mm'),
    'Dil: ' + f.lang,
    '',
    'Onaylamak için başlıktan "' + PENDING_PREFIX + '" kelimesini sil. Reddetmek için etkinliği sil.'
  ].join('\n');
}

function notify_(f) {
  var AY = ['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık'];
  var GUN = ['Pazar','Pazartesi','Salı','Çarşamba','Perşembe','Cuma','Cumartesi'];
  var dd = new Date(f.date + 'T12:00:00Z');
  var tr = dd.getUTCDate() + ' ' + AY[dd.getUTCMonth()] + ' ' + dd.getUTCFullYear() + ', ' + GUN[dd.getUTCDay()];
  var body = describe_(f) + '\n\nAra: tel:' + f.phone +
    '\n\nOnaylamak için takvimde etkinlik adından \'' + PENDING_PREFIX + '\' kelimesini sil; reddetmek için etkinliği sil.';
  var html = '<p><b>' + esc_(f.full_name) + '</b> — ' + esc_(f.date_readable) + '</p>' +
    '<p>Telefon: <a href="tel:' + esc_(f.phone) + '">' + esc_(f.phone) + '</a></p>' +
    '<pre style="font:inherit">' + esc_(describe_(f)) + '</pre>' +
    '<p>Onaylamak için takvimde etkinlik adından \'' + PENDING_PREFIX + '\' kelimesini sil; reddetmek için etkinliği sil.</p>';
  MailApp.sendEmail({ to: OWNER_EMAIL, subject: 'Randevu talebi — ' + tr + ' — ' + f.full_name, body: body, htmlBody: html });
}

// ====== yardımcılar ======
function esc_(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
function fmt_(d) { return Utilities.formatDate(d, TZ, 'yyyy-MM-dd'); }
function startOfDay_(d) { return Utilities.parseDate(fmt_(d), TZ, 'yyyy-MM-dd'); }
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }

// Bir kez elle çalıştır: izinleri verir, takvim kimliğini doğrular
function testSetup() {
  var cal = CalendarApp.getCalendarById(CALENDAR_ID);
  if (!cal) throw new Error('Takvim bulunamadı: CALENDAR_ID doğru mu?');
  console.log('Takvim bulundu: ' + cal.getName());
  console.log('Mail kotası kalan: ' + MailApp.getRemainingDailyQuota());
}
