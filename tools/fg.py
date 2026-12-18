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
def _py(expr):   # Flowgorithm yazımı → Python: ^ üs alır (tırnak dışında)
    out, q = '', False
    for ch in expr:
        if ch == '"': q = not q
        out += '**' if ch == '^' and not q else ch
    return out
import math
def calistir(nodes, girdiler, rastgele=(), fonks=()):
    """Programı örnek girdilerle çalıştırır. rastgele: Random(n) çağrılarının sırayla döndüreceği değerler."""
    out, it, rit, satir, adim = [], iter(girdiler), iter(rastgele), [''], [0]
    FN = {f[0]: f for f in fonks}
    def rnd(n):
        v = next(rit); assert 0 <= v < n, ('Random aralık dışı', v, n); return v
    YER = {'Sqrt': math.sqrt, 'Pi': math.pi, 'Int': lambda x: int(x), 'Len': len, 'Char': lambda t, i: t[i],
           'Random': rnd, 'Abs': abs, 'true': True, 'false': False}
    def cagir(ad):
        def f(*args):
            _, tip, donus, params, govde = FN[ad]
            env, tur = {}, {}
            for (pt, pa), v in zip(params, args): tur[pa] = pt; env[pa] = v
            run(govde, env, tur)
            return env.get(donus) if tip != 'None' else None
        return f
    def ev(e, env):
        ps = _parca(e)
        g = dict(YER); g.update({k: cagir(k) for k in FN}); g.update(env)
        if len(ps) > 1: return ''.join(_yaz(eval(_py(x), {'__builtins__': {}}, g), '') for x in ps)
        return eval(_py(e), {'__builtins__': {}}, g)
    def koy(hedef, v, env, tur):
        m = re.fullmatch(r'(\w+)\[(.+)\]', hedef.replace(' ', ''))
        ad = m.group(1) if m else hedef
        assert ad in tur, ('tanımsız değişken', ad)
        t = tur[ad]
        if t == 'Integer':
            if isinstance(v, str): v = int(v)
            assert float(v) == int(v), ('Integer değişkene kesirli değer', hedef, v); v = int(v)
        elif t == 'Real': v = float(v)
        elif t == 'String': v = str(v)
        if m:
            i = ev(m.group(2), env); assert 0 <= i < len(env[ad]), ('dizi dışı', hedef, i); env[ad][i] = v
        else: env[ad] = v
    def run(ns, env, tur):
        for n in ns:
            adim[0] += 1; assert adim[0] < 400000, 'sonsuz döngü'
            k = n[0]
            if k == 'dec':
                for ad in [x.strip() for x in n[2].split(',')]: tur[ad] = n[1]; env[ad] = None
            elif k == 'arr':
                tur[n[2]] = n[1]; env[n[2]] = [None] * int(ev(str(n[3]), env))
            elif k == 'in': koy(n[1], next(it), env, tur)
            elif k == 'out':
                ps = _parca(n[1])
                t = ''.join(_yaz(ev(p, env), 'Real' if re.fullmatch(r'[A-Za-z_]\w*', p) and tur.get(p) == 'Real' else '') for p in ps)
                if len(n) > 2 and n[2] is False: satir[0] += t
                else: out.append(satir[0] + t); satir[0] = ''
            elif k == 'set': koy(n[1], ev(n[2], env), env, tur)
            elif k == 'if': run(n[2] if ev(n[1], env) else n[3], env, tur)
            elif k == 'while':
                while ev(n[1], env): run(n[2], env, tur)
            elif k == 'for':   # ('for', değişken, başlangıç, bitiş, adım, [gövde]); adım < 0 → azalan
                _, v, bas, bit, adm, govde = n
                assert tur.get(v) == 'Integer', ('For değişkeni Integer tanımlanmalı', v)
                i, son = int(ev(bas, env)), int(ev(bit, env))
                while (i <= son) if adm > 0 else (i >= son):
                    env[v] = i; run(govde, env, tur); i += adm
            else: raise ValueError(k)
    run(nodes, {}, {})
    if satir[0]: out.append(satir[0])
    return out

# ───────── .fprg (Flowgorithm dosyası) ─────────
def _x(s):   # XML öznitelik değeri; ASCII dışı harfler sayısal karakter başvurusu
    s = html.escape(str(s), quote=True).replace('&#x27;', "'")
    return ''.join(c if ord(c) < 128 else '&#%d;' % ord(c) for c in s)
def fprg(ad, hakkinda, nodes, fonks=()):
    def blok(ns, g):
        s = ''
        for n in ns:
            k = n[0]; t = ' ' * g
            if k == 'dec': s += t + '<declare name="%s" type="%s" array="False" size=""/>\n' % (_x(n[2]), n[1])
            elif k == 'arr': s += t + '<declare name="%s" type="%s" array="True" size="%s"/>\n' % (_x(n[2]), n[1], _x(n[3]))
            elif k == 'for':
                s += t + '<for variable="%s" start="%s" end="%s" direction="%s" step="%d">\n' % (_x(n[1]), _x(n[2]), _x(n[3]), 'inc' if n[4] > 0 else 'dec', abs(n[4]))
                s += blok(n[5], g + 4) + t + '</for>\n'
            elif k == 'in': s += t + '<input variable="%s"/>\n' % _x(n[1])
            elif k == 'out': s += t + '<output expression="%s" newline="%s"/>\n' % (_x(n[1]), 'False' if len(n) > 2 and n[2] is False else 'True')
            elif k == 'set': s += t + '<assign variable="%s" expression="%s"/>\n' % (_x(n[1]), _x(n[2]))
            elif k == 'if':
                s += t + '<if expression="%s">\n' % _x(n[1]) + t + '    <then>\n' + blok(n[2], g + 8) + t + '    </then>\n'
                s += (t + '    <else>\n' + blok(n[3], g + 8) + t + '    </else>\n') if n[3] else t + '    <else/>\n'
                s += t + '</if>\n'
            elif k == 'while': s += t + '<while expression="%s">\n' % _x(n[1]) + blok(n[2], g + 4) + t + '</while>\n'
        return s
    ek = ''.join('    <function name="%s" type="%s" variable="%s">\n        <parameters>\n%s        </parameters>\n        <body>\n%s        </body>\n    </function>\n' % (
        _x(f[0]), f[1], _x(f[2] if f[1] != 'None' else ''), ''.join('            <parameter name="%s" type="%s" array="False"/>\n' % (_x(pa), pt) for pt, pa in f[3]), blok(f[4], 12)) for f in fonks)
    return ('<?xml version="1.0"?>\n<flowgorithm fileversion="4.2">\n    <attributes>\n'
            '        <attribute name="name" value="%s"/>\n        <attribute name="authors" value="Atakan &#220;&#231;ler"/>\n'
            '        <attribute name="about" value="%s"/>\n        <attribute name="saved" value="2026-12-18 10:00:00 AM"/>\n    </attributes>\n'
            '    <function name="Main" type="None" variable="">\n        <parameters/>\n        <body>\n%s        </body>\n    </function>\n%s</flowgorithm>\n') % (_x(ad), _x(hakkinda), blok(nodes, 12), ek)

# ───────── SVG (Flowgorithm şekil kuralları) ─────────
RENK = {'term': ('#ffffff', '#5b6470'), 'dec': ('#fff6c9', '#b59a25'), 'arr': ('#fff6c9', '#b59a25'), 'set': ('#ffe3bf', '#c9822a'), 'in': ('#dcebff', '#3a76c4'),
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
    if k == 'arr': return '%s Array %s[%s]' % (n[1], n[2], n[3])
    if k == 'in': return 'Input %s' % n[1]
    if k == 'out': return 'Output %s' % n[1]
    if k == 'set': return '%s = %s' % (n[1], n[2])
    return n[1]
def _sekil(k, t, cx, y, w):
    f, s = RENK[k]; x = cx - w / 2
    if k == 'term': g = '<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="15" fill="%s" stroke="%s" stroke-width="1.4"/>' % (x, y, w, H, f, s)
    elif k in ('in', 'out'): g = '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s" stroke="%s" stroke-width="1.2"/>' % (x + 9, y, x + w + 9, y, x + w - 9, y + H, x - 9, y + H, f, s)
    elif k in ('dec', 'arr'): g = '<rect x="%.1f" y="%.1f" width="%d" height="%d" fill="%s" stroke="%s" stroke-width="1.2"/><line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1"/>' % (x, y, w, H, f, s, x + 6, y, x + 6, y + H, s)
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
    if k in ('while', 'for'):
        t = n[1] if k == 'while' else _for_metin(n); hw = _w(t, 96) + 30; hh = 34; bb = _sira(n[2] if k == 'while' else n[5])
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

def _for_metin(n):
    if n[4] > 0: return '%s = %s to %s' % (n[1], n[2], n[3]) + ('' if n[4] == 1 else ' step %d' % n[4])
    return '%s = %s down to %s' % (n[1], n[2], n[3]) + ('' if n[4] == -1 else ' step %d' % -n[4])
def svg(nodes, bas='Main', son='End'):
    govde = _sira([('term', bas)] + list(nodes) + [('term', son)])
    W = int(max(govde.L, govde.R) * 2 + 24); cx = W / 2; Hh = int(govde.Hh + 20)
    return ('<svg viewBox="0 0 %d %d" width="%d" height="%d" style="max-width:100%%;height:auto" xmlns="http://www.w3.org/2000/svg" font-family="Sat">'
            '<defs><marker id="fgo" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 z" fill="#56606c"/></marker></defs>%s</svg>') % (W, Hh, W, Hh, govde.ciz(cx, 10))
# 'term' düğümü _tek üzerinden çizilir
_eski_metin = _metin_dugum
def _metin_dugum(n): return n[1] if n[0] == 'term' else _eski_metin(n)

# ───────── kitap kutusu ─────────
DOSYALAR = {}   # dosya adı → .fprg içeriği (build.py flowgorithm/ klasörüne yazar)
def fg(kimlik, baslik, nodes, testler, not_='', fonks=(), seviye='Seviye 1'):
    """Flowgorithm çözümü: çizim + doğrulama. testler = [(girdiler, beklenen çıktı satırları[, Random değerleri]), …]
    fonks = [(ad, dönüş türü ya da 'None', dönüş değişkeni, [(tür, parametre), …], [gövde]), …]"""
    for t in testler:
        gir, bek = t[0], t[1]; rs = t[2] if len(t) > 2 else ()
        cik = calistir(nodes, gir, rs, fonks); assert cik == list(bek), ('Flowgorithm çözümü tutmadı', kimlik, gir, cik, bek)
    DOSYALAR[kimlik + '.fprg'] = fprg(baslik, 'Python Usta - %s - %s' % (seviye, baslik), nodes, fonks)
    kisa = lambda b, n=8: ' / '.join(b if len(b) <= n else b[:3] + ['…'] + b[-2:])
    ornek = '; '.join(('girdi ' + kisa([str(x) for x in t[0]], 10).replace(' / ', ', ') + ' → ' if t[0] else '') + kisa(t[1]) for t in testler[:4])
    cizim = svg(nodes) + ''.join(svg(f[4], '%s(%s)' % (f[0], ', '.join('%s %s' % pr for pr in f[3])), 'Return %s' % f[2] if f[1] != 'None' else 'End') for f in fonks)
    return ('<div class="fgw"><div class="fgh"><b>FLOWGORITHM</b><span>%s</span><small>%s.fprg</small></div><div class="fgs">%s</div>'
            '<p class="fgc"><b>Çalıştırınca:</b> %s%s</p></div>') % (E(baslik), kimlik, cizim, E(ornek), (' · ' + not_) if not_ else '')
def ikili(sol, sag): return '<div class="fgp"><div>%s</div>%s</div>' % (sol, sag)
def coz(baslik, *kutular): return '<details class="kkq fgd"><summary>%s</summary><div>%s</div></details>' % (baslik, ''.join(kutular))
