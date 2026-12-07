"""index.html'e Rusça sözlüğü (RU) gömer. _tools/ru.py listesi, en.json sırasıyla eşleşir."""
import json,sys,os,re
sys.path.insert(0,os.path.dirname(__file__))
from ru import RU
en=json.load(open(sys.argv[1]))
assert len(en)==len(RU),(len(en),len(RU))
d=dict(zip(en,RU))
d['Rooms']='Номера'; d['Room types']='Типов номеров'
s=open('index.html',encoding='utf-8').read()
def rep(a,b,c=1):
    global s; assert s.count(a)==c,(s.count(a),a[:70]); s=s.replace(a,b)
rep('<span data-en="Hotel">Konaklama</span> <em data-en="policies">','<span data-en="Hotel" data-ru="Правила">Konaklama</span> <em data-en="policies">')
rep("  var WA='905413254242',KEY='siete-lang'","  var RU="+json.dumps(d,ensure_ascii=False)+";\n  var WA='905413254242',KEY='siete-lang'")
rep("if(en!==undefined){var m=n.nodeValue.match(/^(\\s*)[\\s\\S]*?(\\s*)$/);texts.push([n,n.nodeValue,m[1]+en+(en?m[2]:'')]);}",
    "if(en!==undefined){var m=n.nodeValue.match(/^(\\s*)[\\s\\S]*?(\\s*)$/),ru=(pe.getAttribute&&pe.getAttribute('data-ru'))||RU[norm(en)]||en;texts.push([n,n.nodeValue,m[1]+en+(en?m[2]:''),m[1]+ru+(ru?m[2]:'')]);}")
rep("if(v&&EN[norm(v)])attrs.push([el,a,v,EN[norm(v)]]);","if(v&&EN[norm(v)])attrs.push([el,a,v,EN[norm(v)],RU[norm(EN[norm(v)])]||EN[norm(v)]]);")
rep("var en=l==='en';root.lang=en?'en':'tr';","var ru=l==='ru',en=l!=='tr';root.lang=ru?'ru':en?'en':'tr';")
rep("texts.forEach(function(x){x[0].nodeValue=en?x[2]:x[1]});","texts.forEach(function(x){x[0].nodeValue=ru?x[3]:en?x[2]:x[1]});")
rep("attrs.forEach(function(x){x[0].setAttribute(x[1],en?x[3]:x[2])});","attrs.forEach(function(x){x[0].setAttribute(x[1],ru?x[4]:en?x[3]:x[2])});")
rep("document.title=en?'Siete Hotel Lara · Boutique hotel in Lara, Antalya':tTR;","document.title=en?'Siete Hotel Lara · Boutique hotel in Lara, Antalya':tTR;if(ru)document.title='Siete Hotel Lara · Бутик-отель в Ларе, Анталья';")
rep('"Siete Hotel Lara: a 22-room boutique hotel in Lara, Antalya. Rooms and suites, buffet breakfast, restaurant, pool and WhatsApp booking.":dTR;',
    '"Siete Hotel Lara: a 22-room boutique hotel in Lara, Antalya. Rooms and suites, buffet breakfast, restaurant, pool and WhatsApp booking.":dTR;if(desc&&ru)desc.content="Siete Hotel Lara: бутик-отель на 22 номера в Ларе, Анталья. Номера и люксы, завтрак «шведский стол», ресторан, бассейн и бронирование через WhatsApp.";')
rep("var start=saved||(/^tr\\b/i.test(navigator.language||'tr')?'tr':'en');","var nl=navigator.language||'tr';var start=saved||(/^tr\\b/i.test(nl)?'tr':/^(ru|uk|be|kk)\\b/i.test(nl)?'ru':'en');")
rep('<button type="button" data-lang="en" aria-pressed="false">EN</button></div>','<button type="button" data-lang="en" aria-pressed="false">EN</button><button type="button" data-lang="ru" aria-pressed="false">RU</button></div>')
n=s.count("document.documentElement.lang==='en'")
s=s.replace("document.documentElement.lang==='en'","document.documentElement.lang!=='tr'")
print('lang checks',n)
open('index.html','w',encoding='utf-8').write(s)
