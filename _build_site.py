# builds site/index.html (tr) and site/en/index.html (en). run: python3 _build_site.py
import re, html
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'site')+'/'
def t(s):
    s=s.replace('&','&amp;').replace('<','&lt;')
    return re.sub(r'\[([^\]]+)\]', r'<span class="ph">[\1]</span>', s)
def ph_plain(s): return s  # attribute-safe
EMAIL='info@turco.studio'
DEMO_TO='info@turco.studio'  # demo form mailto recipient (also DEMO_TO in main.js)
IG_USER='studio.turco'
IG_URL='https://instagram.com/studio.turco'
ADDR_TR='Küçükçekmece, İstanbul'
ADDR_EN='Küçükçekmece, Istanbul'

L={}
L['tr']=dict(
 lang='tr', path='', base='/', other='en/', other_label='EN', other_name='English',
 title='turco.studio — Ses senin, gerisi bizde.',
 desc="İstanbul'da bağımsız bir prodüksiyon stüdyosu. Ses senin, gerisi bizde. Kayıt, mix, mastering, prodüksiyon. Demo gönder.",
 og_locale='tr_TR', og_alt='en_US',
 skip='İçeriğe geç', nav_label='Ana gezinme', nav=[('mekan','Mekan'),('hizmetler','Ne yapıyoruz'),('randevu','Randevu'),('demo','Demo')],
 nav_cta='Demo gönder', logo_alt='turco.studio ana sayfa',
 hero_h=['Ses senin,','gerisi bizde.'],
 hero_sub="İstanbul'da bağımsız bir prodüksiyon stüdyosu. Kayıt, mix, mastering, prodüksiyon. Önce dinleriz.",
 cta1='Demo gönder', play='Dinle', pause='Durdur', wave_label='Dalga formu konumu', cta2='Mekanı gör', rec_place='İstanbul',
 s_space='Mekan', space_intro="Burası kalabalık bir stüdyo kompleksi değil. Küçük, sıcak, dikkatle kurulmuş bir yer. Kapıdan girersin, çay gelir, işe başlarız.",
 addr_label='Adres', addr=ADDR_TR,
 rooms=[('booth','Vocal Booth','',"Vokal ve akustik enstrüman için ayrılmış sessiz oda. [mikrofon listesi], [preamp]. Küçük ama rahat. İlk take'te nefesi yakalamak için tasarlandı."),
 ('control','Control Room','',"İşin beynini burada kuruyoruz. Mix ve prodüksiyon odası: [monitör modeli], [konsol / arayüz], [outboard ekipman]. Oda ölçüldü, kalibre edildi. Duyduğun şey gerçektir."),
 ('lounge','Dinlenme Alanı','',"Kayıt arası nefes aldığımız yer. [kanepe, müzik koleksiyonu, çay/kahve imkânı]. Çoğu iyi fikir burada çıkar."),
 ('shoot','Çekim Stüdyosu','sonsuz beyaz',"Köşesiz, dikişsiz beyaz bir fon duvarı; ışık her yere yumuşak düşer. Fotoğraf, video, klip ve içerik çekimleri için. Şarkını kaydettiğin yerde görüntüsünü de çekersin. [alan ölçüsü].")],
 s_serv='Ne yapıyoruz',
 serv=[('Prodüksiyon',"Fikri parçaya çeviririz. Aranje, beat, enstrümantasyon, yön. Sen şarkıyı getir, birlikte ne olacağını bulalım."),
 ('Kayıt',"Vokal, enstrüman, grup. Doğru odada, doğru mikrofonla, rahat bir ortamda."),
 ('Mix & Mastering',"Yeni ve güncel listelerdeki projelerin tarzında, kusursuz ve arkasında durulacak bir mix & mastering sunuyoruz."),
 ('Sanatçı geliştirme',"Ses, repertuvar, canlı performans, yayın planı. Birlikte uzun yol yürüyecek sanatçılarla çalışırız. [Koşullar için: iletişime geç.]")],

 s_book='Randevu', book_intro="Stüdyoyu tam gün kullanıyorsun. Aynı gün yalnızca bir sanatçıyla çalışıyoruz; o gün stüdyo baştan sona senin.",
 notice_lbl='önemli', notice="Bu bir rezervasyon talebidir, onay değildir. Talebini aldıktan sonra verdiğin numaradan seni arayıp teyit edeceğiz. Rezervasyon ancak telefonda onaylandıktan sonra kesinleşir.",
 cal=dict(label='Randevu takvimi',prev='Önceki ay',next='Sonraki ay',free='müsait',booked='dolu',closed='stüdyo kapalı',na='seçilemez',sel='seçili',tag_booked='dolu',sel_lbl='seçilen gün:',none='—',range='en erken yarın · en fazla 3 ay ilerisi',pending='talep var',pend_hint='Bu gün için bekleyen bir talep var. Yine de talep bırakabilirsin; önce gelen teyit edilir.',load_fail='doluluk bilgisi yüklenemedi; talebin yine de bize ulaşır',err_booked='Bu gün az önce doldu, başka bir gün seç.',err_rate='Çok fazla talep gönderildi, biraz sonra tekrar dene.'),
 bf=dict(date=('Seçilen gün',"Tam gün, en erken yarın."),full_name=('Ad soyad',"Seni arayınca kime ulaştığımızı bilelim."),phone=('Telefon',"Seni bu numaradan arayıp teyit edeceğiz."),
   instagram=('Instagram kullanıcı adı',"Başında @ olmadan yazabilirsin. Harf, rakam, nokta ve alt çizgi."),artist_name=('Mahlas',"Sahnede ya da kayıtta nasıl biliniyorsan."),
   purpose=('Ne için?',"Kabaca bir fikir yeter."),note=('Not',"Kaç kişi geleceksiniz, ne üzerinde çalışacaksın, aklındaki ne varsa.")),
 purposes=['Vokal kaydı','Prodüksiyon','Mix & mastering','Çekim stüdyosu (sonsuz beyaz)','Diğer'],
 b_consent_pre="Bilgilerimin randevu talebinin değerlendirilmesi ve beni telefonla arayıp teyit edilmesi amacıyla işlenmesini, ad, telefon gibi talep bilgilerimin stüdyonun Google Takvim'inde saklanmasını ve yalnızca randevu için benimle iletişime geçmek amacıyla kullanılmasını kabul ediyorum. ",
 b_submit='Talep gönder', b_subject='Randevu talebi',
 b_m=dict(date="Takvimden bir gün seç.",phone="Telefon numarası eksik ya da hatalı görünüyor. Örnek: 0532 123 45 67 ya da +90 532 123 45 67."),
 b_ok_title='Talebin bize ulaştı.', b_ok_day='Seçtiğin gün:', b_ok_call_pre='Seni ', b_ok_call_post=' numarasından arayacağız.',
 b_ok_more="Bu bir talep. Henüz onaylanmış bir rezervasyonun yok; telefonda teyit edene kadar gün kesinleşmez.",
 b_err="Bir şey ters gitti, talebin gönderilemedi. Birkaç saniye sonra tekrar dene. Olmazsa info@turco.studio adresine yaz, biz ilgileniriz.",
 s_demo='Demo gönder', demo_intro="Kapı açık. Gönderilen her demoyu dinliyoruz; en beğendiklerimize biz ulaşıyor, ücretsiz yardımcı oluyoruz.",
 mailto_note="Butona tıkladığında e-posta uygulaman bilgilerinle hazır açılır. Ses dosyanı (.wav / .mp3) açılan maile ekleyip gönderebilirsin.",
 copy_pre='Mail uygulaman yok mu? Adresi kopyala:', copy_done='Kopyalandı', copy_aria='E-posta adresini kopyala',
 reply_note="Her demoya [2 hafta] içinde dönüş yapıyoruz. Evet, olumsuz da olsa. Cevap gelmediyse spam klasörüne bak, yine de yoksa yaz.",
 f=dict(instagram=('Instagram kullanıcı adı',"Başında @ olmadan yazabilirsin. Harf, rakam, nokta ve alt çizgi."),artist_name=('Mahlas',"Sahnede ya da kayıtta nasıl biliniyorsan."),email=('E-posta',"Dönüşü buraya yapacağız."),city=('Şehir',"Nerede yaşıyorsun?"),
   genre=('Müzik türü','Türü bil, bilmiyorsan "karışık" yaz. Etiket şart değil.'),link=('Demo linki',"SoundCloud, Spotify, Drive veya Dropbox. Erişim açık olsun, şifre varsa yaz."),
   note=('Kısa not',"Kimsin, ne yapıyorsun, ne arıyorsun? 3–4 cümle yeter.")),
 genres=['Rock / Psikedelik','Pop','Arabesk','Elektronik / Kulüp','Hip-hop / Rap','Bağımsız / Alternatif','Türkü / Halk','Caz','Karışık','Diğer'], select_ph='Seç…', optional='isteğe bağlı', required_lbl='zorunlu', mail_aria='Demo için e-posta taslağı aç',
 consent_pre="Bilgilerimin demo değerlendirmesi ve iletişim amacıyla işlenmesini kabul ediyorum. ", consent_link='[KVKK Aydınlatma Metni]', consent_post=" okudum.",
 submit='Demo gönder', sending='Mail açılıyor…',
 m=dict(required="Bu alan boş kalmasın.",email="E-posta adresi eksik ya da hatalı görünüyor.",url="Link tam görünmüyor. https:// ile başlasın.",handle="Kullanıcı adı yalnızca harf, rakam, nokta ve alt çizgi içerebilir (en fazla 30 karakter).",consent="Devam etmek için onay vermen gerekiyor."),
 ok_title='Mail taslağın hazır.', ok="Mail taslağın hazır. Ses dosyanı ekle ve gönder; gönderdiğin anda demon bize ulaşır. Mail uygulaman açılmadıysa bilgilerini aşağıdaki adrese kendin gönderebilirsin.",
 err="Bir şey ters gitti, demon gönderilemedi. Birkaç saniye sonra tekrar dene. Olmazsa info@turco.studio adresine yaz, biz ilgileniriz.",
 demo_mode='Demo modu: form henüz bir uç noktaya bağlı değil, hiçbir şey gönderilmedi.',
 form_err_sum='Formda düzeltilmesi gereken alanlar var.',
 foot_tag='Yerel DNA. Sınırsız frekans.', contact='İletişim', social='Sosyal',
 legal=['KVKK Aydınlatma Metni','Gizlilik'], bottom='© [2026] turco.studio. Tüm hakları saklıdır. İstanbul\'da yapıldı.', top='Yukarı',
)
L['en']=dict(
 lang='en', path='en/', base='/', other='', other_label='TR', other_name='Türkçe',
 title='turco.studio — Your sound, we do the rest.',
 desc="An independent production studio in Istanbul. Your sound, we do the rest. Recording, mixing, mastering, production. Send a demo.",
 og_locale='en_US', og_alt='tr_TR',
 skip='Skip to content', nav_label='Main navigation', nav=[('space','The Space'),('services','What we do'),('booking','Book a session'),('demo','Demo')],
 nav_cta='Send a demo', logo_alt='turco.studio home',
 hero_h=['Your sound,','we do the rest.'],
 hero_sub="An independent production studio in Istanbul. Recording, mixing, mastering, production. We listen first.",
 cta1='Send a demo', play='Play', pause='Pause', wave_label='Playback position', cta2='See the space', rec_place='Istanbul',
 s_space='The Space', space_intro="This isn't a sprawling studio complex. It's small, warm, and carefully built. You walk in, tea shows up, we start.",
 addr_label='Address', addr=ADDR_EN,
 rooms=[('booth','Vocal Booth','',"A quiet room for vocals and acoustic instruments. [mic list], [preamp]. Small, but comfortable. Built to catch the breath on the first take."),
 ('control','Control Room','',"Where the brain of the session sits. Mixing and production: [monitor model], [console / interface], [outboard gear]. The room's measured and calibrated. What you hear is real."),
 ('lounge','Lounge','',"Where we catch our breath between takes. [couch, record collection, tea/coffee setup]. A lot of good ideas happen here."),
 ('shoot','Shoot Studio','infinity cove',"A seamless white cyclorama: no corners, no seams, light falls softly from everywhere. For photo, video, music clips and content shoots. Record the song here, then shoot how it looks. [floor area].")],
 s_serv='What we do',
 serv=[('Production',"We turn an idea into a track. Arrangement, beats, instrumentation, direction. You bring the song, we figure out what it becomes."),
 ('Recording',"Vocals, instruments, full band. Right room, right mic, relaxed setting."),
 ('Mix & Mastering',"Mix & mastering in the style of what's on today's charts: polished, and something we'll stand behind."),
 ('Artist development',"Sound, repertoire, live performance, release planning. We work with artists we can walk a long road with. [Get in touch for terms.]")],

 s_book='Book a session', book_intro="Sessions are full-day. We work with one artist per day, so the studio is yours from start to finish.",
 notice_lbl='important', notice="This is a booking request, not a confirmation. Once we get it, we'll call the number you gave us to confirm. Your booking only becomes final once we've confirmed it by phone.",
 cal=dict(label='Booking calendar',prev='Previous month',next='Next month',free='available',booked='booked',closed='studio closed',na='not available',sel='selected',tag_booked='booked',sel_lbl='selected day:',none='—',range='tomorrow at the earliest · up to 3 months ahead',pending='requested',pend_hint="There's already a pending request for this day. You can still leave one; whoever is confirmed first gets the day.",load_fail="availability couldn't be loaded; your request will still reach us",err_booked='This day just got booked, please pick another day.',err_rate='Too many requests were sent, please try again in a little while.'),
 bf=dict(date=('Selected day',"Full day, tomorrow at the earliest."),full_name=('Full name',"So we know who we're calling."),phone=('Phone',"We'll call you on this number to confirm."),
   instagram=('Instagram handle',"You can leave out the @. Letters, numbers, dots and underscores."),artist_name=('Artist name',"However you're known on stage or on record."),
   purpose=('What for?',"A rough idea is enough."),note=('Note',"How many of you, what you're working on, anything else on your mind.")),
 purposes=['Vocal recording','Production','Mix & mastering','Shoot studio (infinity cove)','Other'],
 b_consent_pre="I agree to my information being processed to review my booking request and to be called to confirm it. I understand my request details (name, phone, etc.) are stored in the studio's Google Calendar and used only to contact me about this booking. I've read the ",
 b_submit='Send request', b_subject='Booking request',
 b_m=dict(date="Pick a day from the calendar.",phone="That phone number looks incomplete or wrong. Example: 0532 123 45 67 or +90 532 123 45 67."),
 b_ok_title='Your request reached us.', b_ok_day='Your day:', b_ok_call_pre="We'll call you on ", b_ok_call_post='.',
 b_ok_more="This is a request. You don't have a confirmed booking yet; the day isn't locked in until we've confirmed it by phone.",
 b_err="Something went wrong and your request didn't send. Try again in a few seconds. If it keeps happening, write to info@turco.studio and we'll sort it out.",
 s_demo='Send a demo', demo_intro="The door's open. We listen to every demo we get; the ones we love most, we reach out to and help for free.",
 mailto_note="When you click the button, your email app opens with your details filled in. Attach your audio file (.wav / .mp3) to that email and send it.",
 copy_pre='No email app? Copy the address:', copy_done='Copied', copy_aria='Copy the email address',
 reply_note="We reply to every demo within [2 weeks]. Yes, even the \"not this time\" ones. No reply? Check your spam folder. Still nothing? Write to us.",
 f=dict(instagram=('Instagram handle',"You can leave out the @. Letters, numbers, dots and underscores."),artist_name=('Artist name',"However you're known on stage or on record."),email=('Email',"We'll reply here."),city=('City',"Where are you based?"),
   genre=('Genre','Know it? Write it. Don\'t? Put "mixed". No label required.'),link=('Demo link',"SoundCloud, Spotify, Drive or Dropbox. Make it accessible; add the password if needed."),
   note=('Short note',"Who are you, what do you do, what are you looking for? 3–4 sentences is enough.")),
 genres=['Rock / Psychedelic','Pop','Arabesk','Electronic / Club','Hip-hop / Rap','Indie / Alternative','Folk / Türkü','Jazz','Mixed','Other'], select_ph='Choose…', optional='optional', required_lbl='required', mail_aria='Open an email draft for your demo',
 consent_pre="I agree to my information being processed for demo review and contact purposes. I've read the ", consent_link='[Privacy Notice (KVKK)]', consent_post=".",
 submit='Send demo', sending='Opening email…',
 m=dict(required="Please fill this in.",email="That email address looks incomplete or wrong.",url="That link looks incomplete. Start with https://",handle="Handles can only use letters, numbers, dots and underscores (30 characters max).",consent="You need to tick this to continue."),
 ok_title='Your email draft is ready.', ok="Your email draft is ready. Attach your audio file and send it; your demo reaches us the moment you do. If your email app didn't open, send your details to the address below yourself.",
 err="Something went wrong and your demo didn't send. Try again in a few seconds. If it keeps happening, write to info@turco.studio and we'll sort it out.",
 demo_mode='Demo mode: the form is not connected to an endpoint yet, nothing was sent.',
 form_err_sum='Some fields need your attention.',
 foot_tag='Local DNA. Unlimited frequency.', contact='Contact', social='Social',
 legal=['Privacy Notice (KVKK)','Privacy'], bottom='© [2026] turco.studio. All rights reserved. Made in Istanbul.', top='Back to top',
)

import random, math
def wave_svg(W=1200,H=170,seed=11):
    rnd=random.Random(seed); cy=H/2; N=W//3
    # phrase levels (quiet intro, build, loud chorus, breakdown, outro) -> dynamic envelope
    lv=[.10,.22,.45,.38,.62,.55,.30,.16,.50,.80,.90,.74,.86,.60,.34,.20,.09]
    def env(x):
        u=x/W*(len(lv)-1); i=min(int(u),len(lv)-2); a=u-i
        a=a*a*(3-2*a); return lv[i]*(1-a)+lv[i+1]*a
    beat=W/64; hit=0; nxt=0; pts=[]
    for k in range(N+1):
        x=k*W/N
        if x>=nxt:
            hit=rnd.uniform(.7,1.0); nxt+=beat*rnd.choice([.5,1,1,1,1.5])
        hit*=.80
        e=env(x)
        a=e*(.30+.70*hit)*(.78+.22*rnd.random())
        a=min(a+.025*rnd.random(),.97)
        pts.append((x,max(a*(cy-4),1.0)))
    top=' '.join(f'{x:.1f},{cy-a:.1f}' for x,a in pts)
    bot=' '.join(f'{x:.1f},{cy+a:.1f}' for x,a in reversed(pts))
    d=f'M{top} L{bot}Z'
    grid=''.join(f'<line x1="{W*i/16:.0f}" y1="0" x2="{W*i/16:.0f}" y2="{H}"/>' for i in range(1,16))
    return (f'<svg class="clip__svg" viewBox="0 0 {W} {H}" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
      f'<defs><linearGradient id="wf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3aa6a6"/><stop offset=".38" stop-color="#1f7f7f"/><stop offset=".5" stop-color="#004d4d"/><stop offset=".62" stop-color="#1f7f7f"/><stop offset="1" stop-color="#3aa6a6"/></linearGradient></defs>'
      f'<g stroke="#F5F5F3" stroke-opacity=".05" stroke-width="1" vector-effect="non-scaling-stroke">{grid}</g>'
      f'<clipPath id="wfc"><rect id="wf-prog" x="0" y="0" width="0" height="{H}"/></clipPath>'
      f'<path class="clip__base" d="{d}" fill="url(#wf)" stroke="#3aa6a6" stroke-width="1" vector-effect="non-scaling-stroke" stroke-linejoin="round"/>'
      f'<path class="clip__lit" d="{d}" clip-path="url(#wfc)" fill="#3aa6a6" stroke="#3aa6a6" stroke-width="1" vector-effect="non-scaling-stroke" stroke-linejoin="round"/>'
      f'<line x1="0" y1="{cy}" x2="{W}" y2="{cy}" stroke="#F5F5F3" stroke-opacity=".35" stroke-width="1" vector-effect="non-scaling-stroke"/></svg>')
WAVE=wave_svg()
def logo_dims(name,w):
    m=re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"',open(OUT+'assets/'+name).read())
    vw,vh=float(m.group(1)),float(m.group(2)); return w,round(w*vh/vw)
# legal pages (built by _build_legal.py)
LEG={'tr':['/kvkk/','/gizlilik/'],'en':['/en/privacy-notice/','/en/privacy/']}
# section ids
IDS={'tr':['mekan','hizmetler','randevu','demo'],'en':['space','services','booking','demo']}

def build(k,PAGE='home'):
    c=L[k]; b=c['base']; ids=IDS[k]; a=html.escape
    url={'tr':'https://turco.studio/','en':'https://turco.studio/en/'}
    PG={'tr':{'home':'/','book':'/randevu/','demo':'/demo/'},'en':{'home':'/en/','book':'/en/booking/','demo':'/en/demo/'}}
    OTH={'tr':'en','en':'tr'}
    pu=PG[k]
    def nav_html(page):
        out=''
        for i,n in enumerate(c['nav']):
            if i<2: href=('#' if page=='home' else pu['home']+'#')+ids[i]; cur=''
            else:
                pk='book' if i==2 else 'demo'; href=pu[pk]; cur=' aria-current="page"' if page==pk else ''
            out+=f'<li><a href="{href}"{cur}>{a(n[1])}</a></li>'
        return out
    rooms=''
    for i,(key,name,sub,txt) in enumerate(c['rooms']):
        subh=f' <span class="room__sub">{a(sub)}</span>' if sub else ''
        rooms+=f'''
        <article class="room reveal" data-room="{key}">
          <span class="idx">{i+1:02d}</span>
          <h3>{a(name)}{subh}</h3>
          <p>{t(txt)}</p>
        </article>'''
    serv=''.join(f'''
        <li class="svc reveal"><span class="idx">{i+1:02d}</span><h3>{a(n)}</h3><p>{t(d)}</p></li>''' for i,(n,d) in enumerate(c['serv']))
    f=c['f']
    def field(id_,key,typ='text',extra='',req=False,ac='',prefix=''):
        lab,hint=f[key]
        mark=f' <span class="opt">({a(c["required_lbl"] if req else c["optional"])})</span>'
        reqa='required ' if req else ''
        inp=f'<input type="{typ}" id="{id_}" name="{name_of.get(id_,id_)}" {reqa}{ac} aria-describedby="{id_}-hint {id_}-err" {extra}>'
        if prefix: inp=f'<div class="affix"><span class="affix__p" aria-hidden="true">{prefix}</span>{inp}</div>'
        return f'''
          <div class="field" data-field="{id_}">
            <label for="{id_}">{a(lab)}{mark}</label>
            <p class="hint" id="{id_}-hint">{a(hint)}</p>
            {inp}
            <p class="err" id="{id_}-err" hidden></p>
          </div>'''
    name_of={'artist':'artist_name'}
    opts=''.join(f'<option value="{a(g)}">{a(g)}</option>' for g in c['genres'])
    gl,gh=f['genre']; nl,nh=f['note']
    soc=f'<li><span class="soc__n">instagram</span> <a href="{IG_URL}" rel="me noopener">@{IG_USER}</a></li>'
    def mk(x): return a(x[:-1])+'<span class="mark">.</span>' if x.endswith('.') else a(x)
    hero_h=f'<span class="line">{mk(c["hero_h"][0])}</span> <span class="line">{mk(c["hero_h"][1])}</span>'
    cl=c['cal']; bf=c['bf']; bm=c['b_m']
    popts=''.join(f'<option value="{a(g)}">{a(g)}</option>' for g in c['purposes'])
    import datetime
    MINDATE=(datetime.date.today()+datetime.timedelta(days=1)).isoformat()  # static no-JS fallback; main.js recomputes it
    def bfield(id_,name,typ,lh,req,ac,prefix=''):
        lab,hint=lh
        mark=f' <span class="opt">({a(c["required_lbl"] if req else c["optional"])})</span>'
        errid=f' {id_}-err' if req or name=='instagram' else ''
        inp=f'<input type="{typ}" id="{id_}" name="{name}" {"required " if req else ""}{ac} aria-describedby="{id_}-hint{errid}">'
        if prefix: inp=f'<div class="affix"><span class="affix__p" aria-hidden="true">{prefix}</span>{inp}</div>'
        return f'''
          <div class="field" data-field="{id_}">
            <label for="{id_}">{a(lab)}{mark}</label>
            <p class="hint" id="{id_}-hint">{a(hint)}</p>
            {inp}
            <p class="err" id="{id_}-err" hidden></p>
          </div>'''
    m=c['m']
    NAVW=logo_dims('turco-logo-nav.svg',96); FOOTW=logo_dims('turco-logo.svg',360); HEROW=logo_dims('turco-logo.svg',520)
    P=f'{url[k]}'
    home_main=f'''<section class="hero" aria-labelledby="hero-h">
  <div class="wrap g hero__in">
    <p class="rec" aria-hidden="true"><span class="rec__dot"></span> rec <span class="rec__tc" id="tc">00:00:00</span> <span class="rec__sep">/</span> {a(c['rec_place'])}</p>
    <img class="hero__logo" src="{b}assets/turco-logo.svg" alt="turco.studio" width="{HEROW[0]}" height="{HEROW[1]}">
    <h1 id="hero-h" class="hero__h">{hero_h}</h1>
    <div class="clip" id="clip" role="group" aria-label="demo_take_01">
      <div class="clip__head">
        <button class="clip__btn" id="play" type="button" aria-label="{a(c['play'])}" aria-pressed="false" data-play="{a(c['play'])}" data-pause="{a(c['pause'])}"><svg class="ico-play" viewBox="0 0 12 12" width="12" height="12" aria-hidden="true" focusable="false"><path d="M2.5 1.2v9.6L10.6 6z" fill="currentColor"/></svg><svg class="ico-pause" viewBox="0 0 12 12" width="12" height="12" aria-hidden="true" focusable="false"><path d="M2.5 1.5h2.6v9H2.5zM6.9 1.5h2.6v9H6.9z" fill="currentColor"/></svg></button>
        <span class="clip__name">demo_take_01</span>
        <span class="clip__time"><span id="t-cur">0:00</span> / <span id="t-dur">0:16</span><span class="clip__bpm"> · 120 bpm</span></span>
      </div>
      <div class="clip__wave" id="wave" tabindex="0" role="slider" aria-label="{a(c['wave_label'])}" aria-valuemin="0" aria-valuemax="16" aria-valuenow="0" aria-valuetext="0:00 / 0:16">
        {WAVE}
        <div class="clip__ph" aria-hidden="true"></div>
      </div>
      <audio id="audio" preload="metadata" loop></audio>
    </div>
    <p class="hero__sub">{a(c['hero_sub'])}</p>
    <p class="hero__cta"><a class="btn" href="{pu['demo']}">{a(c['cta1'])}</a> <a class="link" href="#{ids[0]}">{a(c['cta2'])} <span aria-hidden="true">↓</span></a></p>
  </div>
</section>

<section class="sec space" id="{ids[0]}" aria-labelledby="space-h">
  <div class="wrap g">
    <header class="sec__h reveal"><span class="idx">01</span><h2 id="space-h">{a(c['s_space'])}</h2></header>
    <div class="space__top">
      <p class="lead reveal">{a(c['space_intro'])}</p>
      <address class="addr reveal"><span class="lbl">{a(c['addr_label'])}</span><span>{a(c['addr'])}</span></address>
    </div>
    <div class="rooms">{rooms}
    </div>
  </div>
</section>

<section class="sec serv" id="{ids[1]}" aria-labelledby="serv-h">
  <div class="wrap g">
    <header class="sec__h reveal"><span class="idx">02</span><h2 id="serv-h">{a(c['s_serv'])}</h2></header>
    <ol class="svcs">{serv}
    </ol>
  </div>
</section>

'''
    book_main=f'''<section class="sec book" id="{ids[2]}" aria-labelledby="book-h">
  <div class="wrap g book__grid">
    <header class="sec__h reveal"><span class="idx">01</span><h2 id="book-h">{a(c['s_book'])}</h2></header>
    <div class="book__left">
      <p class="lead reveal">{a(c['book_intro'])}</p>
      <div class="req-note reveal" role="note"><span class="lbl">{a(c['notice_lbl'])}</span><p>{a(c['notice'])}</p></div>
      <div class="book__pick">
        <div class="cal" id="cal" hidden aria-label="{a(cl['label'])}"
          data-l-label="{a(cl['label'])}" data-l-prev="{a(cl['prev'])}" data-l-next="{a(cl['next'])}" data-l-free="{a(cl['free'])}" data-l-booked="{a(cl['booked'])}" data-l-closed="{a(cl['closed'])}" data-l-na="{a(cl['na'])}" data-l-sel="{a(cl['sel'])}" data-l-tag="{a(cl['tag_booked'])}" data-l-sellbl="{a(cl['sel_lbl'])}" data-l-none="{a(cl['none'])}" data-l-pending="{a(cl['pending'])}" data-l-fail="{a(cl['load_fail'])}" data-l-hint="{a(cl['pend_hint'])}" data-l-errbooked="{a(cl['err_booked'])}" data-l-errrate="{a(cl['err_rate'])}">
          <div class="cal__bar">
            <button class="cal__nav" type="button" id="cal-prev" aria-label="{a(cl['prev'])}"><svg viewBox="0 0 12 12" width="12" height="12" aria-hidden="true" focusable="false"><path d="M8 1.5L3.5 6L8 10.5" fill="none" stroke="currentColor" stroke-width="1.75"/></svg></button>
            <h3 class="cal__title" id="cal-title" aria-live="polite"></h3>
            <button class="cal__nav" type="button" id="cal-next" aria-label="{a(cl['next'])}"><svg viewBox="0 0 12 12" width="12" height="12" aria-hidden="true" focusable="false"><path d="M4 1.5L8.5 6L4 10.5" fill="none" stroke="currentColor" stroke-width="1.75"/></svg></button>
          </div>
          <div class="cal__grid" id="cal-grid" role="grid" aria-labelledby="cal-title"></div>
          <ul class="cal__legend" aria-hidden="true">
            <li><span class="sw sw--free"></span>{a(cl['free'])}</li>
            <li><span class="sw sw--booked"></span>{a(cl['booked'])}</li>
            <li><span class="sw sw--pend"></span>{a(cl['pending'])}</li>
            <li><span class="sw sw--sel"></span>{a(cl['sel'])}</li>
          </ul>
          <p class="cal__note mono" id="cal-note" role="status" hidden></p>
          <p class="cal__range mono">{a(cl['range'])}</p>
        </div>
        <div class="field field--date" data-field="b-date">
          <label for="b-date" id="b-date-label">{a(bf['date'][0])} <span class="opt">({a(c['required_lbl'])})</span></label>
          <p class="hint" id="b-date-hint">{a(bf['date'][1])}</p>
          <input type="date" id="b-date" name="date" form="book-form" required min="{MINDATE}" aria-describedby="b-date-hint b-date-err">
          <p class="sel-line mono" id="b-date-read" aria-live="polite" hidden></p>
          <p class="hint pend-hint" id="b-date-pend" role="status" hidden></p>
          <p class="err" id="b-date-err" hidden></p>
        </div>
      </div>
    </div>
    <div class="demo__form book__form reveal" id="book-card">
      <form id="book-form" novalidate data-subject="{a(c['b_subject'])}"
        data-msg-required="{a(m['required'])}" data-msg-date="{a(bm['date'])}" data-msg-phone="{a(bm['phone'])}" data-msg-handle="{a(m['handle'])}" data-msg-consent="{a(m['consent'])}"
        data-msg-sending="{a(c['sending'])}" data-msg-demo="{a(c['demo_mode'])}">
        <div class="status err-box" id="book-error" role="alert" tabindex="-1" hidden>{t(c['b_err'])}</div>
        <div class="fields">{bfield('b-name','full_name','text',bf['full_name'],True,'autocomplete="name"')}{bfield('b-phone','phone','tel',bf['phone'],True,'autocomplete="tel" inputmode="tel"')}{bfield('b-ig','instagram','text',bf['instagram'],False,'autocomplete="off" autocapitalize="none" autocorrect="off" spellcheck="false" inputmode="text" pattern="[A-Za-z0-9._]{1,30}"','@')}{bfield('b-artist','artist_name','text',bf['artist_name'],False,'autocomplete="nickname"')}
          <div class="field" data-field="b-purpose">
            <label for="b-purpose">{a(bf['purpose'][0])} <span class="opt">({a(c['optional'])})</span></label>
            <p class="hint" id="b-purpose-hint">{a(bf['purpose'][1])}</p>
            <select id="b-purpose" name="purpose" aria-describedby="b-purpose-hint"><option value="">{a(c['select_ph'])}</option>{popts}</select>
          </div>
          <div class="field" data-field="b-note">
            <label for="b-note">{a(bf['note'][0])} <span class="opt">({a(c['optional'])})</span></label>
            <p class="hint" id="b-note-hint">{a(bf['note'][1])}</p>
            <textarea id="b-note" name="note" rows="4" maxlength="600" aria-describedby="b-note-hint b-note-count"></textarea>
            <p class="count mono" id="b-note-count"><span id="b-note-n">0</span> / 600</p>
          </div>
          <div class="field field--check" data-field="b-consent">
            <div class="check">
              <input type="checkbox" id="b-consent" name="consent" required aria-describedby="b-consent-err">
              <label for="b-consent">{a(c['b_consent_pre'])}<a href="{LEG[k][0]}" target="_blank" rel="noopener">{a(c['consent_link'].strip('[]'))}</a>{a(c['consent_post'])}</label>
            </div>
            <p class="err" id="b-consent-err" hidden></p>
          </div>
          <div class="hp" aria-hidden="true"><label>Leave this empty <input type="text" name="_gotcha" tabindex="-1" autocomplete="off"></label></div>
        </div>
        <div class="req-note"><span class="lbl">{a(c['notice_lbl'])}</span><p>{a(c['notice'])}</p></div>
        <button class="btn btn--lg" type="submit" id="b-submit"><span class="btn__t">{a(c['b_submit'])}</span></button>
      </form>
      <div class="status ok-box" id="book-ok" role="status" tabindex="-1" hidden>
        <p class="ok-h"><span class="rec__dot" aria-hidden="true"></span> {a(c['b_ok_title'])}</p>
        <p>{a(c['b_ok_day'])} <strong id="bk-ok-date"></strong></p>
        <p>{a(c['b_ok_call_pre'])}<strong id="bk-ok-phone"></strong>{a(c['b_ok_call_post'])}</p>
        <p>{a(c['b_ok_more'])}</p>
        <div class="req-note"><span class="lbl">{a(c['notice_lbl'])}</span><p>{a(c['notice'])}</p></div>
        <p class="mono demo-flag" id="book-flag" hidden></p>
      </div>
    </div>
  </div>
</section>

'''
    demo_main=f'''<section class="sec demo" id="demo" aria-labelledby="demo-h">
  <div class="wrap g demo__grid">
    <header class="sec__h reveal"><span class="idx">01</span><h2 id="demo-h">{a(c['s_demo'])}</h2></header>
    <div class="demo__txt">
      <p class="lead reveal">{a(c['demo_intro'])}</p>
      <p class="note reveal">{t(c['reply_note'])}</p>
    </div>
    <div class="demo__form reveal">
      <form id="demo-form" novalidate
        data-msg-required="{a(m['required'])}" data-msg-email="{a(m['email'])}" data-msg-url="{a(m['url'])}" data-msg-handle="{a(m['handle'])}" data-msg-consent="{a(m['consent'])}"
        data-msg-sending="{a(c['sending'])}" data-to="{DEMO_TO}" data-msg-summary="{a(c['form_err_sum'])}">
        <div class="status err-box" id="form-error" role="alert" tabindex="-1" hidden>{t(c['err'])}</div>
        <div class="fields">{field('instagram','instagram',req=True,ac='autocomplete="off" autocapitalize="none" autocorrect="off" spellcheck="false" inputmode="text" pattern="[A-Za-z0-9._]{1,30}"',prefix='@')}{field('artist','artist_name',req=True,ac='autocomplete="nickname"')}{field('email','email','email',ac='autocomplete="email" inputmode="email"')}{field('city','city',ac='autocomplete="address-level1"')}
          <div class="field" data-field="genre">
            <label for="genre">{a(gl)} <span class="opt">({a(c['optional'])})</span></label>
            <p class="hint" id="genre-hint">{a(gh)}</p>
            <select id="genre" name="genre" aria-describedby="genre-hint genre-err"><option value="">{a(c['select_ph'])}</option>{opts}</select>
            <p class="err" id="genre-err" hidden></p>
          </div>
          {field('link','link','url',ac='autocomplete="url" inputmode="url" placeholder="https://"')}
          <div class="field" data-field="note">
            <label for="note">{a(nl)} <span class="opt">({a(c['optional'])})</span></label>
            <p class="hint" id="note-hint">{a(nh)}</p>
            <textarea id="note" name="note" rows="5" maxlength="800" aria-describedby="note-hint note-count note-err"></textarea>
            <p class="count mono" id="note-count"><span id="note-n">0</span> / 800</p>
            <p class="err" id="note-err" hidden></p>
          </div>
          <div class="field field--check" data-field="consent">
            <div class="check">
              <input type="checkbox" id="consent" name="consent" required aria-describedby="consent-err">
              <label for="consent">{a(c['consent_pre'])}<a href="{LEG[k][0]}" target="_blank" rel="noopener">{a(c['consent_link'].strip('[]'))}</a>{a(c['consent_post'])}</label>
            </div>
            <p class="err" id="consent-err" hidden></p>
          </div>
          <div class="hp" aria-hidden="true"><label>Leave this empty <input type="text" name="_gotcha" tabindex="-1" autocomplete="off"></label></div>
        </div>
        <button class="btn btn--lg" type="submit" id="submit"><span class="btn__t">{a(c['submit'])}</span></button>
        <p class="mailto-note">{a(c['mailto_note'])}</p>
        <p class="copyline"><span>{a(c['copy_pre'])}</span> <button type="button" class="copy" data-copy="{DEMO_TO}" data-done="{a(c['copy_done'])}" aria-label="{a(c['copy_aria'])}: {DEMO_TO}"><span class="copy__a mono">{DEMO_TO}</span><svg class="ico" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false"><rect x="8" y="8" width="12" height="12" fill="none" stroke="currentColor" stroke-width="1.75"/><path d="M16 8V4H4v12h4" fill="none" stroke="currentColor" stroke-width="1.75"/></svg><span class="copy__s mono" role="status"></span></button></p>
      </form>
      <div class="status ok-box" id="form-ok" role="status" tabindex="-1" hidden>
        <p class="ok-h"><span class="rec__dot" aria-hidden="true"></span> {a(c['ok_title'])}</p>
        <p>{a(c['ok'][len(c['ok_title']):].strip())}</p>
        <p class="copyline"><span>{a(c['copy_pre'])}</span> <button type="button" class="copy" data-copy="{DEMO_TO}" data-done="{a(c['copy_done'])}" aria-label="{a(c['copy_aria'])}: {DEMO_TO}"><span class="copy__a mono">{DEMO_TO}</span><svg class="ico" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false"><rect x="8" y="8" width="12" height="12" fill="none" stroke="currentColor" stroke-width="1.75"/><path d="M16 8V4H4v12h4" fill="none" stroke="currentColor" stroke-width="1.75"/></svg><span class="copy__s mono" role="status"></span></button></p>
      </div>
    </div>
  </div>
</section>
'''
    def doc(page,main):
      title={'home':c['title'],'book':f"{c['nav'][2][1]} — turco.studio",'demo':f"{c['nav'][3][1]} — turco.studio"}[page]
      desc={'home':c['desc'],'book':c['book_intro'],'demo':c['demo_intro']}[page]
      P='https://turco.studio'+pu[page]
      trh='https://turco.studio'+PG['tr'][page]; enh='https://turco.studio'+PG['en'][page]
      logo_href='#top' if page=='home' else pu['home']
      lang_href=PG[OTH[k]][page]
      b='/'
      return f'''<!doctype html>
<html lang="{c['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{a(title)}</title>
<meta name="description" content="{a(desc)}">
<meta name="theme-color" content="#000000">
<meta name="color-scheme" content="dark">
<link rel="canonical" href="{P}">
<link rel="alternate" hreflang="tr" href="{trh}">
<link rel="alternate" hreflang="en" href="{enh}">
<link rel="alternate" hreflang="x-default" href="{trh}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="turco.studio">
<meta property="og:title" content="{a(title)}">
<meta property="og:description" content="{a(desc)}">
<meta property="og:url" content="{P}">
<meta property="og:locale" content="{c['og_locale']}">
<meta property="og:locale:alternate" content="{c['og_alt']}">
<meta property="og:image" content="https://turco.studio/assets/turco-logo.svg">
<meta name="twitter:card" content="summary">
<link rel="icon" href="{b}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{b}assets/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{b}css/style.css">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"MusicGroup","name":"turco.studio","url":"{P}","logo":"https://turco.studio/assets/turco-logo.svg","description":"{a(desc)}","email":"{EMAIL}","sameAs":["{IG_URL}"]}}</script>
</head>
<body>
<a class="skip" href="#main">{a(c['skip'])}</a>
<header class="nav" id="top">
  <div class="nav__in">
    <a class="nav__logo" href="{logo_href}" aria-label="{a(c['logo_alt'])}"><img src="{b}assets/turco-logo-nav.svg" alt="turco.studio" width="{NAVW[0]}" height="{NAVW[1]}"></a>
    <nav class="nav__links" aria-label="{a(c['nav_label'])}"><ul>{nav_html(page)}</ul></nav>
    <div class="nav__r">
      <a class="lang" href="{lang_href}" hreflang="{'en' if k=='tr' else 'tr'}" lang="{'en' if k=='tr' else 'tr'}" title="{a(c['other_name'])}"><span aria-hidden="true">{k.upper()} / </span><span class="lang__o">{c['other_label']}</span><span class="sr-only">{a(c['other_name'])}</span></a>
      <a class="btn btn--sm" href="{pu['demo']}">{a(c['nav_cta'])}</a>
    </div>
  </div>
</header>

<main id="main">
{main}
</main>

<footer class="foot">
  <div class="wrap g">
    <div class="foot__top">
      <div class="foot__brand">
        <img class="foot__logo" src="{b}assets/turco-logo.svg" alt="turco.studio" width="{FOOTW[0]}" height="{FOOTW[1]}" loading="lazy">
        <p class="foot__tag">{a(c['foot_tag'])}</p>
      </div>
      <dl class="foot__info">
        <div><dt class="lbl">{a(c['addr_label'])}</dt><dd>{a(c['addr'])}</dd></div>
        <div><dt class="lbl">{a(c['social'])}</dt><dd><ul class="soc">{soc}</ul></dd></div>
      </dl>
    </div>
    <div class="foot__bot">
      <p>{t(c['bottom'])}</p>
      <p id="kvkk"><a href="{LEG[k][0]}">{a(c['legal'][0])}</a> · <a href="{LEG[k][1]}">{a(c['legal'][1])}</a></p>
      <p><a href="#top">{a(c['top'])} <span aria-hidden="true">↑</span></a></p>
    </div>
  </div>
</footer>
<script src="{b}js/main.js" defer></script>
</body>
</html>
'''
    return doc('home',home_main) if PAGE=='home' else doc('book',book_main) if PAGE=='book' else doc('demo',demo_main)
def w(path,txt):
    os.makedirs(os.path.dirname(OUT+path),exist_ok=True); open(OUT+path,'w').write(txt)
for kk,paths in (('tr',{'home':'index.html','book':'randevu/index.html','demo':'demo/index.html'}),('en',{'home':'en/index.html','book':'en/booking/index.html','demo':'en/demo/index.html'})):
    for pg,pth in paths.items(): w(pth,build(kk,pg))
import _build_legal  # legal pages
