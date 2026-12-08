"""Kampanya açılış sayfalarını üretir: /jakuzili-suit/, /serpme-kahvalti/, /yilbasi/
Fiyat veya metin değişince bu dosyadaki SAYFALAR sözlüğünü güncelleyip çalıştırın:
    python3 _tools/kampanya_sayfalari.py
"""
import os, json, html, urllib.parse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://www.sietehotel.com'
WA = 'https://wa.me/905413254242?text='

CSS = '''
:root{--ivory:#f7f3ed;--paper:#fdfbf7;--ink:#2b2926;--muted:#6c675f;--line:#e3dcd1;--accent:#e59a3f;--accent-ink:#9a5a17;--dark:#262421;--serif:"Cormorant Garamond",Georgia,"Times New Roman",serif;--sans:"Jost",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color-scheme:light}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--ivory);color:var(--ink);font-family:var(--sans);font-weight:300;font-size:16.5px;line-height:1.7;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%;height:auto}
a{color:inherit}
:focus-visible{outline:1.5px solid var(--accent);outline-offset:3px}
.wrap{max-width:1040px;margin:0 auto;padding:0 max(20px,env(safe-area-inset-left,0px))}
h1,h2{font-family:var(--serif);font-weight:600;text-wrap:balance}
.hdr{border-bottom:1px solid var(--line);background:var(--paper)}
.hdr .wrap{display:flex;align-items:center;justify-content:space-between;padding-top:14px;padding-bottom:14px}
.hdr img{width:104px}
.hdr a.back{font-size:12px;font-weight:500;letter-spacing:.2em;text-transform:uppercase;text-decoration:none;border-bottom:1px solid var(--accent);padding-bottom:4px}
.label{font-size:11.5px;font-weight:500;letter-spacing:.28em;text-transform:uppercase;color:var(--accent-ink)}
.hero{display:grid;grid-template-columns:1fr 1fr;gap:clamp(24px,5vw,64px);align-items:center;padding:clamp(32px,6vw,72px) 0}
.hero h1{font-size:clamp(34px,5vw,58px);line-height:1.06;margin:14px 0 16px}
.hero h1 em{font-style:normal;color:var(--accent-ink)}
.hero p.lead{color:var(--muted);max-width:46ch}
.hero img{width:100%;aspect-ratio:4/5;object-fit:cover}
.price{font-family:var(--serif);font-weight:600;font-size:46px;line-height:1;margin:22px 0 6px}
.price small{font-family:var(--sans);font-size:13px;font-weight:400;color:var(--muted);letter-spacing:.06em;margin-left:8px}
.btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}
.btn{display:inline-flex;align-items:center;justify-content:center;text-decoration:none;font-size:12.5px;font-weight:500;letter-spacing:.22em;text-transform:uppercase;padding:15px 26px;border:1px solid var(--dark)}
.btn-dark{background:var(--dark);color:var(--paper)}
.btn-dark:hover{background:var(--accent-ink);border-color:var(--accent-ink)}
.btn-line:hover{background:var(--dark);color:var(--paper)}
.sec{padding:clamp(28px,5vw,56px) 0;border-top:1px solid var(--line)}
.sec h2{font-size:clamp(24px,3vw,34px);line-height:1.15;margin-bottom:18px}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:clamp(20px,4vw,48px)}
ul.inc{list-style:none}
ul.inc li{padding:11px 0;border-bottom:1px solid var(--line);display:flex;justify-content:space-between;gap:16px;align-items:baseline}
ul.inc li b{font-weight:500;white-space:nowrap}
ul.inc li:before{content:"";display:none}
.note{font-size:13.5px;color:var(--muted);margin-top:14px}
.gal{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.gal img{width:100%;aspect-ratio:3/2;object-fit:cover}
details{border-bottom:1px solid var(--line);padding:14px 0}
summary{cursor:pointer;font-weight:400;font-size:17px}
details p{color:var(--muted);margin-top:8px}
.ftr{background:var(--dark);color:#d9d3c8;padding:36px 0;margin-top:clamp(28px,5vw,56px);font-size:14.5px}
.ftr a{color:#fff}
.ftr .wrap{display:flex;flex-wrap:wrap;gap:10px 28px;justify-content:space-between}
@media (max-width:760px){.hero,.cols{grid-template-columns:1fr}.hero img{order:-1;aspect-ratio:4/3}.gal{grid-template-columns:1fr 1fr}}
'''

def wa(msg): return WA + urllib.parse.quote(msg)

SAYFALAR = {
 'jakuzili-suit': dict(
  title="Jakuzili Suit | Antalya Lara'da Jakuzili Otel Odası · Siete Hotel Lara",
  desc="Antalya Lara'da jakuzili otel odası: Siete Hotel Lara Jakuzili Suit. Oda içinde jakuzi, oturma alanı, balkon ve açık büfe kahvaltı. WhatsApp'tan rezervasyon.",
  label="Odalar ve Süitler", h1="Jakuzili <em>Suit</em>",
  lead="Antalya Lara Caddesi'ndeki butik otelimizin en özel odası. Oda içinde jakuzi, ayrı oturma alanı ve balkon; yıl dönümü, balayı ve özel geceler için.",
  img="siete-hotel-lara-jakuzili-suit-yatak-ve-jakuzi.jpg", alt="Siete Hotel Lara Jakuzili Suit, yatak ve oda içi jakuzi",
  price=None,
  wa_msg="Merhaba, Siete Hotel Lara Jakuzili Suit için müsaitlik ve fiyat bilgisi almak istiyorum.",
  wa_btn="Müsaitlik sor",
  h2a="Odada neler var?",
  inc=[("Oda içinde jakuzi",""),("Çift kişilik yatak ve ayrı oturma alanı",""),("Balkon",""),("Duşakabinli banyo",""),("Klima, TV, mini bar, su ısıtıcı",""),("Ücretsiz Wi-Fi",""),("Açık büfe kahvaltı","dahil")],
  h2b="Yılbaşına özel",
  text_b="31 Aralık gecesi Jakuzili Suit <b>9.499 ₺</b>. Hoş geldin ikramları, peynir tabağı, meyve tabağı ve odaya özel kahvaltı servisi fiyata dahildir. Yerler sınırlıdır.",
  gal=[("siete-hotel-lara-jakuzili-suit-kopuklu-jakuzi.jpg","Jakuzili suit, köpüklü jakuzi"),("siete-hotel-lara-jakuzili-suit-iki-kisilik-balkon.jpg","Jakuzili suit, iki kişilik balkon"),("siete-hotel-lara-jakuzili-suit-oturma-alani-tv-ve-mini-bar.jpg","Jakuzili suit, oturma alanı, TV ve mini bar")],
  faq=[("Jakuzi odanın içinde mi?","Evet. Jakuzi odanın içindedir ve yalnızca o odada kalan misafirler kullanır."),
       ("Kahvaltı fiyata dahil mi?","Evet. Oda fiyatına açık büfe kahvaltı dahildir; kahvaltı 07:00–10:00 arasında servis edilir."),
       ("Giriş ve çıkış saatleri nedir?","Giriş 14:00, çıkış 12:00'dir."),
       ("Otopark var mı?","Otelin özel otoparkı yoktur; misafirlerimiz yan sokağa ücretsiz park eder.")],
 ),
 'serpme-kahvalti': dict(
  title="Lara'da Serpme Kahvaltı | Havuz Başında · Siete Hotel Lara Antalya",
  desc="Antalya Lara'da havuz başında serpme kahvaltı, kişi başı 899 ₺. Peynir çeşitleri, sıcak lezzetler, taze hamur işleri ve sınırsız çay. Dışarıdan misafirlere açık, rezervasyonla.",
  label="Dışarıdan misafirlere de açık", h1="Lara'da <em>serpme kahvaltı</em>",
  lead="Siete Hotel Lara'nın havuz başında, sakin bir avluda serpme kahvaltı. Otelde kalmasanız da gelebilirsiniz; masanızı önceden ayırtmanız yeterli.",
  img="siete-hotel-lara-havuz-basi-serpme-kahvalti.jpg", alt="Siete Hotel Lara'da havuz başında serpme kahvaltı sofrası",
  price=("899 ₺","kişi başı"),
  wa_msg="Merhaba, Siete Hotel Lara serpme kahvaltı için rezervasyon yapmak istiyorum.",
  wa_btn="Kahvaltı rezervasyonu",
  h2a="Sofrada neler var?",
  inc=[("Peynir çeşitleri",""),("Sıcak lezzetler",""),("Taze çıkmış hamur işleri",""),("Sınırsız çay","")],
  h2b="Bilmeniz gerekenler",
  text_b="Serpme kahvaltı <b>yalnızca rezervasyonla</b> verilir ve en fazla <b>12 kişi</b> kabul edilir. Adres: Şirinyalı Mah. Lara Cad. No:189, Muratpaşa / Antalya. Araçla gelen misafirlerimiz yan sokağa ücretsiz park edebilir.",
  gal=[("siete-hotel-lara-havuz-gunduz.jpg","Siete Hotel Lara havuzu, gündüz"),("siete-hotel-lara-acik-bufe-kahvalti.jpg","Siete Hotel Lara açık büfe kahvaltı"),("siete-hotel-lara-kahvalti-salonu.jpg","Siete Hotel Lara kahvaltı salonu")],
  faq=[("Otelde kalmıyorum, kahvaltıya gelebilir miyim?","Evet. Serpme kahvaltımız dışarıdan gelen misafirlere de açıktır."),
       ("Rezervasyon şart mı?","Evet. Serpme kahvaltı yalnızca rezervasyonla verilir; WhatsApp'tan yazmanız yeterlidir."),
       ("En fazla kaç kişi gelebiliriz?","En fazla 12 kişi kabul ediyoruz."),
       ("Fiyat ne kadar?","Kişi başı 899 ₺.")],
 ),
 'yilbasi': dict(
  title="Antalya Lara Yılbaşı Otel Fiyatları 2027 · Siete Hotel Lara",
  desc="Antalya Lara'da yılbaşı konaklaması: 31 Aralık gecesi oda fiyatları 4.500 ₺'den başlar. Kahvaltı, 2 içecek ve ikramlar dahil. Jakuzili Suit 9.499 ₺. WhatsApp'tan rezervasyon.",
  label="31 Aralık 2026", h1="Yeni yıla <em>Siete'de merhaba</em>",
  lead="Antalya Lara'da sakin ve şık bir yılbaşı gecesi için 31 Aralık'a özel oda fiyatlarımız. Tüm odalarda kahvaltı, 2 içecek ve ikramlar dahildir.",
  img="siete-hotel-lara-binasi-gece.jpg", alt="Siete Hotel Lara binası, gece",
  price=("4.500 ₺","'den başlayan fiyatlarla"),
  wa_msg="Merhaba, Siete Hotel Lara'da yılbaşı gecesi (31 Aralık) için oda rezervasyonu yapmak istiyorum.",
  wa_btn="Yılbaşı rezervasyonu",
  h2a="31 Aralık gecesi oda fiyatları",
  inc=[("Promo Oda","4.500 ₺"),("Standart Oda","5.100 ₺"),("Deniz Manzaralı Oda","6.000 ₺"),("Junior Suit · 2 kişi","7.500 ₺"),("Junior Suit · 4 kişi","10.000 ₺"),("Jakuzili Suit","9.499 ₺")],
  h2b="Fiyata dahil olanlar",
  text_b="Tüm odalarda <b>kahvaltı, 2 içecek ve ikramlar</b> dahildir. Jakuzili Suit'te ayrıca hoş geldin ikramları, peynir tabağı, meyve tabağı ve odaya özel kahvaltı servisi vardır. Fiyatlar 31 Aralık gecesi içindir; yerler sınırlıdır.",
  gal=[("siete-hotel-lara-jakuzili-suit-yatak-ve-jakuzi.jpg","Jakuzili suit, yatak ve jakuzi"),("siete-hotel-lara-havuz-ve-selale-gece.jpg","Siete Hotel Lara havuzu ve şelale, gece"),("siete-hotel-lara-junior-suit-yatak-bolumu.jpg","Junior suit, yatak bölümü")],
  faq=[("Yılbaşı fiyatlarına kahvaltı dahil mi?","Evet. Tüm odalarda kahvaltı, 2 içecek ve ikramlar fiyata dahildir."),
       ("Fiyatlar kişi başı mı, oda başı mı?","Fiyatlar 31 Aralık gecesi için oda fiyatıdır. Junior Suit'te 2 ve 4 kişilik fiyatlar ayrıdır."),
       ("Rezervasyonu nasıl yaparım?","WhatsApp hattımızdan (0541 325 42 42) yazarak rezervasyon yapabilirsiniz."),
       ("Giriş ve çıkış saatleri nedir?","Giriş 14:00, çıkış 12:00'dir.")],
  expires="2027-01-01",
 ),
}

def sayfa(slug, p):
    url = f'{SITE}/{slug}/'
    e = html.escape
    ld = [{"@context":"https://schema.org","@type":"WebPage","name":p['title'],"url":url,"description":p['desc'],
           "isPartOf":{"@id":SITE+"/#hotel"},"primaryImageOfPage":f"{SITE}/img/{p['img']}"},
          {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p['faq']]},
          {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
              {"@type":"ListItem","position":1,"name":"Siete Hotel Lara","item":SITE+"/"},
              {"@type":"ListItem","position":2,"name":p['h1'].replace('<em>','').replace('</em>',''),"item":url}]}]
    price = f'<div class="price">{p["price"][0]}<small>{p["price"][1]}</small></div>' if p.get('price') else ''
    inc = ''.join(f'<li><span>{e(a)}</span>{"<b>"+e(b)+"</b>" if b else ""}</li>' for a,b in p['inc'])
    gal = ''.join(f'<img src="img/{f}" alt="{e(a)}" loading="lazy" width="1200" height="800">' for f,a in p['gal'])
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in p['faq'])
    exp = f'\n<meta name="robots" content="index, follow, max-image-preview:large, unavailable_after: {p["expires"]}">' if p.get('expires') else '\n<meta name="robots" content="index, follow, max-image-preview:large">'
    return f'''<!DOCTYPE html>
<html lang="tr">
<head>
<base href="/">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['desc'])}">
<link rel="canonical" href="{url}">{exp}
<meta name="theme-color" content="#f7f3ed">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Siete Hotel Lara">
<meta property="og:locale" content="tr_TR">
<meta property="og:title" content="{e(p['title'])}">
<meta property="og:description" content="{e(p['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/{p['img']}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Jost:wght@300;400;500&display=swap">
<link rel="preload" as="image" href="img/{p['img']}" fetchpriority="high">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
<header class="hdr"><div class="wrap"><a href="/" aria-label="Siete Hotel Lara ana sayfa"><img src="img/siete-lara.png" alt="Siete Hotel Lara" width="251" height="149"></a><a class="back" href="/">Otel sayfası</a></div></header>
<main>
<div class="wrap">
<section class="hero">
<div><p class="label">{e(p['label'])}</p><h1>{p['h1']}</h1><p class="lead">{e(p['lead'])}</p>{price}
<div class="btns"><a class="btn btn-dark" href="{wa(p['wa_msg'])}" target="_blank" rel="noopener">{e(p['wa_btn'])}</a><a class="btn btn-line" href="tel:+902423234242">0242 323 42 42</a></div></div>
<img src="img/{p['img']}" alt="{e(p['alt'])}" width="1200" height="1500" fetchpriority="high">
</section>
<section class="sec"><div class="cols"><div><h2>{e(p['h2a'])}</h2><ul class="inc">{inc}</ul></div><div><h2>{e(p['h2b'])}</h2><p>{p['text_b']}</p><p class="note">Siete Hotel Lara · Şirinyalı Mah. Lara Cad. No:189, Muratpaşa / Antalya</p></div></div></section>
<section class="sec"><div class="gal">{gal}</div></section>
<section class="sec"><h2>Sık sorulan sorular</h2>{faq}</section>
<section class="sec"><h2>Siete Hotel Lara'da diğer fırsatlar</h2><div class="btns">{''.join(f'<a class="btn btn-line" href="/{s}/">{e(n)}</a>' for s,n in [('jakuzili-suit','Jakuzili Suit'),('serpme-kahvalti','Serpme kahvaltı'),('yilbasi','Yılbaşı 2027')] if s!=slug)}<a class="btn btn-line" href="/#kampanyalar">Kış kampanyası</a></div></section>
</div>
</main>
<footer class="ftr"><div class="wrap"><span>Siete Hotel Lara · Lara Cad. No:189, Antalya</span><span><a href="{wa('Merhaba, Siete Hotel Lara hakkında bilgi almak istiyorum.')}" target="_blank" rel="noopener">WhatsApp 0541 325 42 42</a> · <a href="mailto:info@sietehotel.com">info@sietehotel.com</a></span></div></footer>
</body>
</html>
'''

for slug, p in SAYFALAR.items():
    for f in [p['img']] + [g[0] for g in p['gal']]:
        assert os.path.exists(os.path.join(ROOT, 'img', f)), 'görsel yok: ' + f
    os.makedirs(os.path.join(ROOT, slug), exist_ok=True)
    open(os.path.join(ROOT, slug, 'index.html'), 'w', encoding='utf-8').write(sayfa(slug, p))
    print(slug + '/index.html yazıldı')
