# -*- coding: utf-8 -*-
"""Flowgorithm: programı (küçük bir ağaç) hem Flowgorithm dosyasına (.fprg) hem de Flowgorithm şekil kurallarıyla çizilmiş SVG'ye çevirir.
Düğümler:  ('dec', 'Integer'|'Real'|'String'|'Boolean', 'a, b')  ('in', 'a')  ('out', 'ifade')  ('set', 'degisken', 'ifade')
           ('if', 'koşul', [True dalı], [False dalı])  ('while', 'koşul', [gövde])
İfadeler Flowgorithm yazımıyla: & birleştirir, == eşittir, != farklı, and / or / not, % kalan.
Her program derlemede küçük bir yorumlayıcıyla örnek girdilerle çalıştırılır; beklenen çıktı tutmazsa derleme durur."""
import html, os, re
E = lambda s: html.escape(str(s), quote=False)
A = lambda s: html.escape(str(s), quote=True)

# ───────── yorumlayıcı (doğrulama) ─────────
def _parca(expr):
    """& ile birleştirilen parçaları tırnak dışından böl"""
    out, cur, q = [], '', False
    for ch in expr:
        if ch == '"': q = not q
        if ch == '&' and not q: out.append(cur.strip()); cur = ''
        else: cur += ch
    out.append(cur.strip()); return out
def _yaz(v, tur):
    if isinstance(v, bool): return 'true' if v else 'false'
    if isinstance(v, float) and tur != 'Real' and v == int(v): return str(int(v))
    if isinstance(v, float): return ('%.10g' % v)
    return str(v)
def _py(expr):   # kitapta eşitlik hep == ile yazılır (Flowgorithm ikisini de kabul eder)
    return expr
def calistir(nodes, girdiler):
    env, tur, out, it = {}, {}, [], iter(girdiler)
    def ev(e):
        return eval(_py(e), {'__builtins__': {}}, dict(env))
    def run(ns, adim=[0]):
        for n in ns:
            adim[0] += 1; assert adim[0] < 100000, 'sonsuz döngü'
            k = n[0]
            if k == 'dec':
                for ad in [x.strip() for x in n[2].split(',')]: tur[ad] = n[1]; env[ad] = None
            elif k == 'in':
                assert n[1] in tur, ('tanımsız değişken', n[1])
                v = next(it); t = tur[n[1]]
                env[n[1]] = int(v) if t == 'Integer' else float(v) if t == 'Real' else str(v)
            elif k == 'out':
                out.append(''.join(_yaz(ev(p), 'Real' if re.fullmatch(r'[A-Za-z_]\w*', p) and tur.get(p) == 'Real' else '') for p in _parca(n[1])))
            elif k == 'set':
                assert n[1] in tur, ('tanımsız değişken', n[1])
                v = ev(n[2]); t = tur[n[1]]
                if t == 'Integer':
                    assert float(v) == int(v), ('Integer değişkene kesirli değer', n); v = int(v)
                elif t == 'Real': v = float(v)
                env[n[1]] = v
            elif k == 'if': run(n[2] if ev(n[1]) else n[3])
            elif k == 'while':
                while ev(n[1]): run(n[2])
            else: raise ValueError(k)
    run(nodes, [0]); return out

# ───────── .fprg (Flowgorithm dosyası) ─────────
def _x(s):   # XML öznitelik değeri; ASCII dışı harfler sayısal karakter başvurusu
    s = html.escape(str(s), quote=True).replace('&#x27;', "'")
    return ''.join(c if ord(c) < 128 else '&#%d;' % ord(c) for c in s)
def fprg(ad, hakkinda, nodes):
    def blok(ns, g):
        s = ''
        for n in ns:
            k = n[0]; t = ' ' * g
            if k == 'dec': s += t + '<declare name="%s" type="%s" array="False" size=""/>\n' % (_x(n[2]), n[1])
            elif k == 'in': s += t + '<input variable="%s"/>\n' % _x(n[1])
            elif k == 'out': s += t + '<output expression="%s" newline="True"/>\n' % _x(n[1])
            elif k == 'set': s += t + '<assign variable="%s" expression="%s"/>\n' % (_x(n[1]), _x(n[2]))
            elif k == 'if':
                s += t + '<if expression="%s">\n' % _x(n[1]) + t + '    <then>\n' + blok(n[2], g + 8) + t + '    </then>\n'
                s += (t + '    <else>\n' + blok(n[3], g + 8) + t + '    </else>\n') if n[3] else t + '    <else/>\n'
                s += t + '</if>\n'
            elif k == 'while': s += t + '<while expression="%s">\n' % _x(n[1]) + blok(n[2], g + 4) + t + '</while>\n'
        return s
    return ('<?xml version="1.0"?>\n<flowgorithm fileversion="4.2">\n    <attributes>\n'
            '        <attribute name="name" value="%s"/>\n        <attribute name="authors" value="Atakan &#220;&#231;ler"/>\n'
            '        <attribute name="about" value="%s"/>\n        <attribute name="saved" value="2026-12-18 10:00:00 AM"/>\n    </attributes>\n'
            '    <function name="Main" type="None" variable="">\n        <parameters/>\n        <body>\n%s        </body>\n    </function>\n</flowgorithm>\n') % (_x(ad), _x(hakkinda), blok(nodes, 12))

# ───────── SVG (Flowgorithm şekil kuralları) ─────────
RENK = {'term': ('#ffffff', '#5b6470'), 'dec': ('#fff6c9', '#b59a25'), 'set': ('#ffe3bf', '#c9822a'), 'in': ('#dcebff', '#3a76c4'),
        'out': ('#dcf3d6', '#3d9440'), 'if': ('#fde6f0', '#c0477f'), 'while': ('#ece3fb', '#7a52c7')}
FS, H, G = 10.5, 30, 20
def _w(t, en=84): return max(en, int(len(t) * FS * 0.58) + 26)
def _metin(x, y, t, renk='#1d2430', w=500):
    return '<text x="%.1f" y="%.1f" font-size="%s" font-weight="%d" fill="%s" text-anchor="middle">%s</text>' % (x, y, FS, w, renk, E(t))
def _ok(pts, uc=True):
    return '<polyline points="%s" fill="none" stroke="#56606c" stroke-width="1.2"%s/>' % (' '.join('%.1f,%.1f' % p for p in pts), ' marker-end="url(#fgo)"' if uc else '')
def _etiket(x, y, t, bas='start'):
    return '<text x="%.1f" y="%.1f" font-size="8.6" font-weight="700" fill="%s" text-anchor="%s">%s</text>' % (x, y, '#2e7d32' if t == 'True' else '#b3261e', bas, t)
def _metin_dugum(n):
    k = n[0]
    if k == 'dec': return '%s %s' % (n[1], n[2])
    if k == 'in': return 'Input %s' % n[1]
    if k == 'out': return 'Output %s' % n[1]
    if k == 'set': return '%s = %s' % (n[1], n[2])
    return n[1]
def _sekil(k, t, cx, y, w):
    f, s = RENK[k]; x = cx - w / 2
    if k == 'term': g = '<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="15" fill="%s" stroke="%s" stroke-width="1.4"/>' % (x, y, w, H, f, s)
    elif k in ('in', 'out'): g = '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s" stroke="%s" stroke-width="1.2"/>' % (x + 9, y, x + w + 9, y, x + w - 9, y + H, x - 9, y + H, f, s)
    elif k == 'dec': g = '<rect x="%.1f" y="%.1f" width="%d" height="%d" fill="%s" stroke="%s" stroke-width="1.2"/><line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1"/>' % (x, y, w, H, f, s, x + 6, y, x + 6, y + H, s)
    else: g = '<rect x="%.1f" y="%.1f" width="%d" height="%d" fill="%s" stroke="%s" stroke-width="1.2"/>' % (x, y, w, H, f, s)
    return g + _metin(cx, y + 19.5, t, w=700 if k == 'term' else 500)

class _B:   # yerleşim kutusu: merkezden sola L, sağa R, yükseklik Hh, çiz(cx, y) → svg
    def __init__(s, L, R, Hh, ciz): s.L, s.R, s.Hh, s.ciz = L, R, Hh, ciz
def _tek(n):
    t = _metin_dugum(n); w = _w(t)
    return _B(w / 2 + 10, w / 2 + 10, H, lambda cx, y: _sekil(n[0], t, cx, y, w))
def _sira(ns):
    bs = [_dugum(n) for n in ns]
    if not bs: return _B(10, 10, 0, lambda cx, y: '')
    L = max(b.L for b in bs); R = max(b.R for b in bs); Hh = sum(b.Hh for b in bs) + G * (len(bs) - 1)
    def ciz(cx, y):
        s = ''; yy = y
        for i, b in enumerate(bs):
            if i: s += _ok([(cx, yy - G), (cx, yy)])
            s += b.ciz(cx, yy); yy += b.Hh + G
        return s
    return _B(L, R, Hh, ciz)
def _dugum(n):
    k = n[0]
    if k == 'if':
        t = n[1]; dw = max(_w(t, 96) + 34, 120); dh = 44
        tb, eb = _sira(n[2]), _sira(n[3])
        rx = max(dw / 2 + 14, tb.L + 18); lx = max(dw / 2 + 14, eb.R + 18)
        icH = max(tb.Hh, eb.Hh); Hh = dh + G + icH + G + 6
        L = lx + max(eb.L, 12); R = rx + max(tb.R, 12)
        def ciz(cx, y):
            s = '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s" stroke="%s" stroke-width="1.2"/>' % (cx, y, cx + dw / 2, y + dh / 2, cx, y + dh, cx - dw / 2, y + dh / 2, *RENK['if']) + _metin(cx, y + dh / 2 + 4, t, w=700)
            by = y + dh + G; jy = by + icH + G
            s += _ok([(cx + dw / 2, y + dh / 2), (cx + rx, y + dh / 2), (cx + rx, by)] if n[2] else [(cx + dw / 2, y + dh / 2), (cx + rx, y + dh / 2), (cx + rx, jy)], bool(n[2])) + _etiket(cx + dw / 2 + 4, y + dh / 2 - 4, 'True')
            s += _ok([(cx - dw / 2, y + dh / 2), (cx - lx, y + dh / 2), (cx - lx, by)] if n[3] else [(cx - dw / 2, y + dh / 2), (cx - lx, y + dh / 2), (cx - lx, jy)], bool(n[3])) + _etiket(cx - dw / 2 - 4, y + dh / 2 - 4, 'False', 'end')
            if n[2]: s += tb.ciz(cx + rx, by) + _ok([(cx + rx, by + tb.Hh), (cx + rx, jy)], False)
            if n[3]: s += eb.ciz(cx - lx, by) + _ok([(cx - lx, by + eb.Hh), (cx - lx, jy)], False)
            s += _ok([(cx - lx, jy), (cx - 5, jy)], False) + _ok([(cx + rx, jy), (cx + 5, jy)], False)
            s += '<circle cx="%.1f" cy="%.1f" r="5" fill="#fff" stroke="#56606c" stroke-width="1.2"/>' % (cx, jy)
            return s + _ok([(cx, jy + 5), (cx, jy + 6)], False)
        return _B(L, R, Hh, ciz)
    if k == 'while':
        t = n[1]; hw = _w(t, 96) + 30; hh = 34; bb = _sira(n[2])
        sol = max(hw / 2, bb.L) + 22; sag = max(hw / 2, bb.R) + 22
        Hh = hh + G + bb.Hh + G + 10
        def ciz(cx, y):
            x0, x1, e = cx - hw / 2, cx + hw / 2, 12
            s = '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s" stroke="%s" stroke-width="1.2"/>' % (x0 + e, y, x1 - e, y, x1, y + hh / 2, x1 - e, y + hh, x0 + e, y + hh, x0, y + hh / 2, *RENK['while']) + _metin(cx, y + hh / 2 + 4, t, w=700)
            by = y + hh + G
            s += _ok([(cx, y + hh), (cx, by)]) + _etiket(cx + 5, y + hh + 12, 'True')
            s += bb.ciz(cx, by); ey = by + bb.Hh
            s += _ok([(cx, ey), (cx, ey + 8), (cx - sol, ey + 8), (cx - sol, y + hh / 2), (x0, y + hh / 2)])
            jy = ey + G + 4
            s += _ok([(x1, y + hh / 2), (cx + sag, y + hh / 2), (cx + sag, jy), (cx, jy)], False) + _etiket(x1 + 4, y + hh / 2 - 4, 'False')
            return s + _ok([(cx, jy), (cx, y + Hh)], False)
        return _B(sol + 8, sag + 8, Hh, ciz)
    return _tek(n)

def svg(nodes):
    govde = _sira([('term', 'Main')] + list(nodes) + [('term', 'End')])
    W = int(max(govde.L, govde.R) * 2 + 24); cx = W / 2; Hh = int(govde.Hh + 20)
    return ('<svg viewBox="0 0 %d %d" width="%d" height="%d" style="max-width:100%%;height:auto" xmlns="http://www.w3.org/2000/svg" font-family="Sat">'
            '<defs><marker id="fgo" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 z" fill="#56606c"/></marker></defs>%s</svg>') % (W, Hh, W, Hh, govde.ciz(cx, 10))
# 'term' düğümü _tek üzerinden çizilir
_eski_metin = _metin_dugum
def _metin_dugum(n): return n[1] if n[0] == 'term' else _eski_metin(n)

# ───────── kitap kutusu ─────────
DOSYALAR = {}   # dosya adı → .fprg içeriği (build.py flowgorithm/ klasörüne yazar)
def fg(kimlik, baslik, nodes, testler, not_=''):
    """Flowgorithm çözümü: çizim + doğrulama. testler = [(girdiler, beklenen çıktı satırları), …]"""
    for gir, bek in testler:
        cik = calistir(nodes, gir); assert cik == list(bek), ('Flowgorithm çözümü tutmadı', kimlik, gir, cik, bek)
    DOSYALAR[kimlik + '.fprg'] = fprg(baslik, 'Python Usta - Seviye 1 - ' + baslik, nodes)
    kisa = lambda b: ' / '.join(b if len(b) <= 8 else b[:3] + ['…'] + b[-2:])
    ornek = '; '.join(('girdi ' + ', '.join(map(str, g)) + ' → ' if g else '') + kisa(b) for g, b in testler[:4])
    return ('<div class="fgw"><div class="fgh"><b>FLOWGORITHM</b><span>%s</span><small>%s.fprg</small></div><div class="fgs">%s</div>'
            '<p class="fgc"><b>Çalıştırınca:</b> %s%s</p></div>') % (E(baslik), kimlik, svg(nodes), E(ornek), (' · ' + not_) if not_ else '')
def ikili(sol, sag): return '<div class="fgp"><div>%s</div>%s</div>' % (sol, sag)
def coz(baslik, *kutular): return '<details class="kkq fgd"><summary>%s</summary><div>%s</div></details>' % (baslik, ''.join(kutular))
