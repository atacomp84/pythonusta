# -*- coding: utf-8 -*-
"""Python Usta PDF'leri: index.html içindeki bookdata'dan kitap ve föy kitabı üretir (WeasyPrint).
Kullanım: python3 tools/pdf.py [çıktı klasörü]   → Python-Usta-Egitim-Kitabi.pdf, Python-Usta-Atolye-Foyleri.pdf"""
import re, json, os, sys, html
from weasyprint import HTML
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'pdf')
os.makedirs(OUT, exist_ok=True)
h = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
D = json.loads(re.search(r'id="bookdata">(.*?)</script>', h, re.S).group(1).replace('<\\/', '</'))
# sürüm 18: öğretmene özel içerik sayfada değil; derlemenin yazdığı cozum/ dosyalarından geri konur
_CZD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cozum')
CZ = {r['k']: r['h'] for r in json.load(open(os.path.join(_CZD, 'pyusta-cozumler.json'), encoding='utf-8'))['rows']}
SINAVK = json.load(open(os.path.join(_CZD, 'pdf-ek.json'), encoding='utf-8'))['sinav']
def _geri(x):
    if isinstance(x, str): return re.sub(r'<div class="ogr" data-cz="(\w+)"[^>]*>.*?</div><!--/ogr-->', lambda m: '<div class="ogr">%s</div><!--/ogr-->' % CZ[m.group(1)], x, flags=re.S)
    if isinstance(x, list): return [_geri(y) for y in x]
    if isinstance(x, dict): return {k: _geri(v) for k, v in x.items()}
    return x
D = _geri(D)
SURUM = re.search(r'id="appv">([^<]*)<', h).group(1)
E = html.escape

def temiz(s, cevap=True):
    """uygulama HTML'ini baskıya uyarlar"""
    s = re.sub(r' data-inp="[^"]*"', '', s)
    def _fgboy(m):   # Flowgorithm çizimi: baskıda kesin boy (en çok 150 × 170 mm)
        w, h = int(m.group(1)), int(m.group(2)); k = min(150 / (w * .2646), 170 / (h * .2646), 1.0)
        return '<svg viewBox="0 0 %d %d" style="width:%.1fmm;height:%.1fmm"' % (w, h, w * .2646 * k, h * .2646 * k)
    s = re.sub(r'<svg viewBox="0 0 (\d+) (\d+)" width="\d+" height="\d+" style="max-width:100%;height:auto"', _fgboy, s)
    def _akis(m):   # Python akış şeması: boş yanları kırp, yazı ~9 pt olsun (en çok 160 × 200 mm)
        g = m.group(0); h = int(m.group(1)); xs = [float(v) for v in re.findall(r' x="([\d.]+)"', g)]
        xs += [float(a) + float(b) for a, b in re.findall(r' x="([\d.]+)" y="[\d.]+" width="([\d.]+)"', g)]
        xs += [float(v) for v in re.findall(r'(?<=[" ])([\d.]+),[\d.]+', g)]
        x0, x1 = max(min(xs) - 34, 0), min(max(xs) + 34, 470); w = x1 - x0
        k = min(1.25 * .3528, 160 / w, 200 / h)   # mm / birim
        return re.sub(r'<svg width="470pt" height="\d+pt" viewBox="0 0 470 (\d+)"', '<svg style="width:%.1fmm;height:%.1fmm;max-width:none;max-height:none" viewBox="%.1f 0 %.1f %d"' % (w * k, h * k, x0, w, h), g, count=1)
    s = re.sub(r'<svg width="470pt" height="\d+pt" viewBox="0 0 470 (\d+)".*?</svg>', _akis, s, flags=re.S)
    s = re.sub(r'<details class="kkq[^"]*"><summary>(.*?)</summary>', r'<div class="kkq"><p class="kks">\1</p>', s, flags=re.S).replace('</details>', '</div>')
    s = re.sub(r'<button class="opt" data-l="(.)"><span>.</span><em>(.*?)</em></button>', r'<div class="opt"><b>\1)</b> \2</div>', s, flags=re.S)
    s = re.sub(r'<div class="cli py">(<div class="bar">[^\n]*?</div><pre>)([^<]*)', lambda m: ('<div class="cli py uzun">' if m.group(2).count('\n') > 34 else '<div class="cli py">') + m.group(1) + m.group(2), s)
    if not cevap: s = re.sub(r'<p class="ogr-kilit">.*?</p>', '', s.replace(' Cevaplar öğretmenin sınıfına açınca görünür.', ''))
    if not cevap: s = re.sub(r'<p class="ogr-kilit">.*?</p>', '', re.sub(r'<div class="ogr"><div class="ans">.*?</div></div><!--/ogr-->|<div class="ans">.*?</div>', '', s, flags=re.S))
    return s

CSS = '''
@page{size:A4;margin:18mm 16mm 20mm 16mm;@bottom-left{content:string(alt);font:8pt "DM Sans";color:#667}@bottom-right{content:counter(page);font:600 9pt "DM Sans";color:#334}}
@page kapak{margin:0;@bottom-left{content:none}@bottom-right{content:none}}
@page bos{@bottom-left{content:none}}
*{box-sizing:border-box}
body{font:10.2pt/1.5 "DM Sans","DejaVu Sans",sans-serif;color:#1a2230}
h1{font-size:21pt;line-height:1.15;margin:0 0 4mm;string-set:alt content()}
h2{font-size:14pt;margin:7mm 0 3mm;break-after:avoid}
h3{font-size:11.6pt;margin:6mm 0 2mm;break-after:avoid;color:#12314a}
p{margin:0 0 2.4mm;orphans:2;widows:2}
code{font:9pt "DejaVu Sans Mono",monospace;background:#eef2f6;padding:0 2px;border-radius:2px}
.kapak{page:kapak;height:297mm;background:#0f1b2b;color:#fff;padding:60mm 24mm 0;break-after:page}
.kapak .ust{font:600 11pt "DM Sans";letter-spacing:.2em;color:#7fd1a6}
.kapak h1{font-size:44pt;margin:8mm 0 4mm;color:#fff;string-set:none}
.kapak p{font-size:14pt;color:#c9d6e4;max-width:130mm}
.kapak .yazar{position:absolute;bottom:30mm;left:24mm;font-size:12pt;color:#fff}
.kapak .kod{margin-top:18mm;font:12pt/1.6 "DejaVu Sans Mono";color:#9fe3bd;background:#16263a;border-radius:4mm;padding:8mm;width:120mm}
.kunye{page:bos;break-after:page;padding-top:150mm;font-size:9pt;color:#445}
.icd{break-after:page}.icd h2{string-set:alt "İçindekiler"}
.icd .sv{font-weight:700;margin:4mm 0 1mm;padding:1.2mm 2.5mm;color:#fff;border-radius:1.5mm}
.icd a{display:block;color:inherit;text-decoration:none;padding:.5mm 2.5mm}
.icd a::after{content:leader(".") target-counter(attr(href),page);color:#556}
.icd a.f{color:#556;font-size:9pt;padding-left:8mm}
.sev{break-before:page;break-after:page;page:bos;padding-top:80mm}
.sev .no{font:700 60pt "DM Sans";line-height:1}.sev h1{font-size:30pt}.sev p{font-size:12pt;color:#445;max-width:140mm}
.sev ol{margin-top:8mm;font-size:11pt;color:#334}
.ders{break-before:page}
.et{display:inline-block;font:700 8.5pt "DM Sans";letter-spacing:.08em;color:#fff;border-radius:10mm;padding:.8mm 3.2mm;margin-bottom:2.5mm}
.bolum{margin-top:8mm;border-top:1.2pt solid #1a2230;padding-top:2mm;font:700 9pt "DM Sans";letter-spacing:.12em;text-transform:uppercase;color:#334;break-after:avoid}
.box{border:.6pt solid #c9d6e4;border-left:2.4pt solid #0a7eae;border-radius:1.5mm;padding:2.2mm 3mm 1mm;margin:3mm 0;background:#f6fafd;break-inside:avoid}
.box .lbl{font:700 8.4pt "DM Sans";letter-spacing:.04em;color:#0a5f86;margin-bottom:1mm}
.box.warn{border-left-color:#d0731b;background:#fff8f0}.box.warn .lbl{color:#a2540c}
.box.task{border-left-color:#2f8f5b;background:#f3faf6}.box.task .lbl{color:#1f6e44}
.box.verify{border-left-color:#6d4fc2;background:#f7f5fd}.box.verify .lbl{color:#523a9a}
.box.life{border-left-color:#b8336a;background:#fdf5f8}.box.life .lbl{color:#8f2552}
.box.note{border-left-color:#445;background:#f4f6f8}.box.note .lbl{color:#334}
.kst{font-weight:600;margin:3.5mm 0 1.2mm;break-after:avoid}.kst span{display:inline-block;width:5mm;height:5mm;line-height:5mm;text-align:center;border-radius:50%;background:#1a2230;color:#fff;font-size:8pt;margin-right:2mm}
.cli{margin:1.5mm 0 0;border:.6pt solid #1a2230;border-radius:1.5mm;overflow:hidden;break-inside:avoid}
.cli .bar{background:#1a2230;color:#c9d6e4;font:7.6pt "DejaVu Sans Mono";padding:.9mm 2.5mm}.cli .bar i{display:none}
.cli pre{margin:0;padding:2mm 2.5mm;font:8.6pt/1.42 "DejaVu Sans Mono",monospace;white-space:pre-wrap;word-break:break-word;background:#f7f9fb}
.cli.alg pre{background:#fffdf5}.cli.uzun,.cli.uzun+.pyx{break-inside:auto}
.pyx{margin:0 0 3mm;border-left:2pt solid #2f8f5b;padding:.8mm 0 .8mm 2.5mm;break-inside:avoid}
.pyx span{font:700 7.2pt "DM Sans";letter-spacing:.1em;text-transform:uppercase;color:#2f8f5b}
.pyx.err{border-left-color:#c0392b}.pyx.err span{color:#c0392b}
.pyx pre{margin:.4mm 0 0;font:8.6pt/1.4 "DejaVu Sans Mono",monospace;white-space:pre-wrap;word-break:break-word}
.pyx svg{max-width:60mm;max-height:50mm;border:.4pt solid #c9d6e4}
.cli+.cli,.cli+p,.cli+h3,.cli+.box{margin-top:3mm}
.tw{margin:2.5mm 0 3.5mm}table{border-collapse:collapse;width:100%;font-size:9.2pt}th,td{border:.5pt solid #c9d6e4;padding:1.2mm 2mm;text-align:left;vertical-align:top}th{background:#e9f0f6;font-weight:700}tr{break-inside:avoid}
.kkq{border:.6pt dashed #8a97a6;border-radius:1.5mm;padding:1.5mm 2.5mm;margin:2mm 0}.kks{font:700 8.4pt "DM Sans";color:#556;margin-bottom:1mm}
.quiz{border:.6pt solid #c9d6e4;border-radius:1.5mm;padding:2mm 3mm;margin:3mm 0;break-inside:avoid}.quiz .q{margin-bottom:1.2mm}.opt{margin:.4mm 0 .4mm 3mm}
.ans{margin-top:1.5mm;font-size:8.6pt;color:#556;border-top:.4pt dotted #8a97a6;padding-top:1mm}
.step{display:flex;gap:2.5mm;margin:1.8mm 0;break-inside:avoid}.step .n{flex:none;width:5.5mm;height:5.5mm;line-height:5.5mm;text-align:center;border-radius:1.2mm;background:#e9f0f6;font:700 8.6pt "DM Sans"}
.cizalan{display:block;height:85mm;border:.4mm dashed #9aa8b6;border-radius:2mm;margin:3mm 0;padding:1.5mm 2.5mm;break-inside:avoid}.cizalan small{color:#6b7a89;font-size:8pt;font-weight:700;letter-spacing:.04em}
.fig{text-align:center;margin:3mm 0;break-inside:avoid}.fig svg{max-width:120mm;max-height:150mm}.fgw{border:.3mm solid #cfd6de;border-radius:2mm;margin:3mm 0;break-inside:avoid}.fgh{padding:1.5mm 3mm;border-bottom:.3mm solid #cfd6de;font-size:9.5pt}.fgh b{color:#7a52c7;font-size:7.5pt;letter-spacing:.08em;margin-right:3mm}.fgh span{font-weight:700}.fgh small{float:right;color:#667;font-size:7.5pt}.fgs{text-align:center;padding:2mm}.fgs svg{max-width:150mm}.fgc{margin:0;padding:1.5mm 3mm;font-size:8.6pt;color:#334}.fgp>div>.fig{margin-bottom:1mm}.cap{font-size:8.6pt;color:#556}
ol.num{margin:2mm 0 3mm 5mm;padding:0}ol.num li{margin-bottom:1mm}
.foy{break-before:page}.foyb{background:#1a2230;color:#fff;border-radius:1.5mm;padding:2.5mm 4mm;margin-bottom:3mm}.foyb small{font:700 8pt "DM Sans";letter-spacing:.14em;color:#9fe3bd}.foyb h1,.foyb h2{color:#fff;margin:0;font-size:15pt;border:0}
.fhead{display:flex;gap:5mm;font-size:9pt;margin:0 0 3mm;border-bottom:.6pt solid #1a2230;padding-bottom:2mm}.fhead u{display:inline-block;width:38mm;border-bottom:.5pt solid #556;text-decoration:none}.fhead u.s{width:18mm}
.fq{margin:2mm 0}.ln{border-bottom:.5pt solid #8a97a6;height:7mm}
.exq{display:flex;gap:2.5mm;break-inside:avoid}.exq .qn{flex:none;width:6mm;font-weight:700}.exq .quiz{flex:1;margin:1.2mm 0}
.note{font-size:9.4pt;color:#445;margin-bottom:3mm}
.als{break-inside:avoid;margin:2.2mm 0;padding-left:7mm;position:relative}.als .no{position:absolute;left:0;font-weight:700}.als .cv{font-size:9pt;color:#556}
.ak{columns:2;column-gap:8mm;font-size:8.8pt}.ak p{break-inside:avoid;margin-bottom:1.2mm}
.odev li{margin-bottom:1mm;break-inside:avoid}.odev li:last-child{break-after:avoid}
a{color:inherit;text-decoration:none}
'''
def sayfa(govde, ad):
    doc = '<!doctype html><html lang="tr"><meta charset="utf-8"><title>%s</title><meta name="author" content="Atakan Üçler"><style>%s</style><body>%s' % (ad, CSS, govde)
    yol = os.path.join(OUT, ad + '.pdf'); d = HTML(string=doc).render(); d.write_pdf(yol); print(ad, len(d.pages), 'sayfa'); return yol

def kapak(alt, acik):
    return ('<div class="kapak"><div class="ust">ATAKAN ÜÇLER</div><h1>Python Usta</h1><p>%s</p><div class="kod">print("Merhaba, Python!")<br>for adim in range(1, %d):<br>&nbsp;&nbsp;&nbsp;&nbsp;ogren(adim)</div><div class="yazar">%s</div></div>' % (alt, sum(len(L['lessons']) for L in D['levels']) + 1, acik) +
            '<div class="kunye"><b>Python Usta — Python Eğitim Kitabı</b><br>Yazan: Atakan Üçler<br>© 2026 Atakan Üçler. Tüm hakları saklıdır. Yazarın yazılı izni olmadan çoğaltılamaz, dağıtılamaz.<br>Kod örneklerinin “Ekranda” çıktıları, kodlar gerçekten çalıştırılarak üretilmiştir (Python 3.13).<br>Kodları bu PDF’ten kopyalamayın: PDF’ten kopyalanan metinde satır başı boşlukları (girintiler) ve boş satırlar kaybolabilir; Python kodu girintisiz çalışmaz. Kodu kendiniz yazın ya da sitedeki <b>Kopyala</b> düğmesini kullanın.<br>Uygulama %s ile aynı içerik.</div>' % SURUM)
def foy_html(x, L):
    return '<section class="foy" id="foy%d"><div class="foyb"><small>ATÖLYE FÖYÜ %d · DERS %s · %d DK</small><h2 style="string-set:alt \'Atölye Föyü %d\'">%s</h2></div>%s</section>' % (x['foy'], x['foy'], x['num'], x.get('foy_min', 30), x['foy'], x['foy_title'], temiz(x['foy_html']))
def coz_html(x):
    return '<section class="foy" id="coz%d"><div class="foyb"><small>ÇÖZÜM · FÖY %d · DERS %s</small><h2 style="string-set:alt \'Föy %d — Çözüm\'">%s</h2></div>%s</section>' % (x['foy'], x['foy'], x['num'], x['foy'], x['foy_title'], temiz(re.sub(r'<p class="ogr-kilit">.*?</p>', '', x['sol_html'])))

PR = {}
for s in D['practice']: PR.setdefault(s['lesson'], []).append(s)
# ───────── kitap (öğrenci sürümünde föy çözümleri, cevap anahtarları, öğretmen ekleri ve Flowgorithm cevapları yok) ─────────
def kitap(ogrenci=False):
    EK = [e for e in D.get('ekler', []) if not (ogrenci and e['title'].startswith('Öğretmen için'))]
    t0 = (lambda h: re.sub(r'<div class="ogr">.*?</div><!--/ogr-->', '', re.sub(r'<details class="kkq fgd">.*?</details>', '', h, flags=re.S), flags=re.S)) if ogrenci else (lambda h: re.sub(r'<p class="ogr-kilit">.*?</p>', '', h))
    t = lambda h: re.sub(r'🔒 ([^<]*?) öğretmenin sınıfına açınca görünür\.', r'🔒 \1 öğretmen kitabındadır.', t0(h))
    b = kapak(('Öğrenci kitabı — ' if ogrenci else '') + 'Python Eğitim Kitabı — sıfırdan projeye: %d seviye, %d ders, %d atölye föyü, %d alıştırma.' % (len(D['levels']), sum(len(L['lessons']) for L in D['levels']), sum(1 for L in D['levels'] for x in L['lessons'] if x.get('foy')), sum(len(s['items']) for s in D['practice'])), 'Atakan Üçler · 2026')
    ic = '<div class="icd"><h2>İçindekiler</h2>'
    for L in D['levels']:
        ic += '<div class="sv" style="background:%s">Seviye %d — %s</div>' % (L['color'], L['n'], L['name'])
        for x in L['lessons']: ic += '<a href="#d%s">%s &nbsp;%s</a>' % (x['num'].replace('.', '-'), x['num'], x['title'])
        ic += '<a href="#sinav%d">Seviye %d sınavı</a>' % (L['n'], L['n'])
    ic += '<div class="sv" style="background:#334">Ekler</div>' + ('' if ogrenci else '<a href="#ak">Alıştırma cevapları</a><a href="#sk">Sınav cevap anahtarı</a>') + ''.join('<a href="#%s">%s</a>' % (e['id'], e['title']) for e in EK) + '</div>'
    b += ic
    ak = ''; sk = ''
    for L in D['levels']:
        b += '<section class="sev"><div class="no" style="color:%s">%d</div><h1>%s</h1><p>%s</p><ol start="1">%s</ol></section>' % (L['color'], L['n'], L['name'], L['desc'], ''.join('<li value="%d">%s &nbsp;%s</li>' % (i + 1, x['num'], x['title']) for i, x in enumerate(L['lessons'])))
        for x in L['lessons']:
            k = x['num'].replace('.', '-')
            b += '<section class="ders" id="d%s"><span class="et" style="background:%s">SEVİYE %d · DERS %s</span><h1>%s</h1>%s' % (k, L['color'], L['n'], x['num'], x['title'], temiz(t(x['html'])))
            if x.get('ex'): b += '<div class="bolum">İkinci örnek — %s</div>%s' % (x['ex_title'], temiz(x['ex']))
            for s in PR.get(x['num'], []):
                b += '<div class="bolum">Alıştırmalar — %s</div><p>%s %s</p>' % (s['title'], s['intro'], 'Cevaplarını Python Usta uygulamasında kontrol edebilirsin.' if ogrenci else 'Cevaplar kitabın sonunda.')
                cv = []
                for i, it in enumerate(s['items'], 1):
                    b += '<div class="als"><span class="no">%d.</span>%s<div class="cv">%s</div></div>' % (i, temiz(it['q']), ' &nbsp; '.join('%s: ………………' % f[0] for f in it['f']))
                    cv.append('<b>%d.</b> %s' % (i, '; '.join(E(str(f[1][0])) for f in it['f'])))
                ak += '<p><b>Ders %s · %s</b> — %s</p>' % (x['num'], s['title'], ' &nbsp; '.join(cv))
            o = D['odev'].get(x['num'])
            if o: b += '<div class="bolum">Ödevler</div><ol class="num odev">%s</ol><p style="font-size:9pt;color:#556;break-before:avoid">Teslim: %s</p>' % (''.join('<li>%s</li>' % g for g in o['g']), o['t'])
            b += '</section>'
            if x.get('foy'): b += foy_html(x, L) + ('' if ogrenci else coz_html(x))
        b += '<section class="ders" id="sinav%d"><span class="et" style="background:%s">SEVİYE %d</span><h1>Seviye %d Sınavı</h1>%s</section>' % (L['n'], L['color'], L['n'], L['n'], temiz(L['exam'], cevap=False))
        sk += '<p><b>Seviye %d:</b> %s</p>' % (L['n'], ' &nbsp; '.join('%d-%s' % (i + 1, a) for i, a in enumerate(SINAVK[str(L['n'])])))
    if not ogrenci: b += '<section class="ders" id="ak"><h1>Alıştırma Cevapları</h1><div class="ak">%s</div></section><section class="ders" id="sk"><h1>Sınav Cevap Anahtarı</h1>%s<p>Bölüm B görevleri öğretmen tarafından değerlendirilir.</p></section>' % (ak, sk)
    b += ''.join('<section class="ders" id="%s"><span class="et" style="background:#334">EK</span><h1>%s</h1>%s</section>' % (e['id'], e['title'], temiz(t(e['html']))) for e in EK)
    return b
if '--foy' not in sys.argv:
    sayfa(kitap(), 'Python-Usta-Egitim-Kitabi')
    sayfa(kitap(ogrenci=True), 'Python-Usta-Ogrenci-Kitabi')
# ───────── föy kitabı ─────────
f = kapak('Atölye Föyleri — %d föy. Her föy bir dersin uygulamasıdır; çözümler öğretmen kitabındadır.' % sum(1 for L in D['levels'] for x in L['lessons'] if x.get('foy')), 'Atakan Üçler · 2026')
f += '<div class="icd"><h2>Föy dizini</h2>'
for L in D['levels']:
    f += '<div class="sv" style="background:%s">Seviye %d — %s</div>' % (L['color'], L['n'], L['name'])
    for x in L['lessons']:
        if x.get('foy'): f += '<a href="#foy%d">Föy %d &nbsp;%s &nbsp;(Ders %s · %d dk)</a>' % (x['foy'], x['foy'], x['foy_title'], x['num'], x.get('foy_min', 30))
f += '</div>'
f += ''.join(foy_html(x, L) for L in D['levels'] for x in L['lessons'] if x.get('foy'))
sayfa(f, 'Python-Usta-Atolye-Foyleri')
