# -*- coding: utf-8 -*-
"""Python Usta içerik yardımcıları. Kod örneklerinin 'Ekranda' çıktısı elle yazılmaz: derleme sırasında kod gerçekten çalıştırılır."""
import json, html, io, contextlib, builtins, traceback, re
E = lambda s: html.escape(s, quote=False)
def p(*t): return ''.join('<p>%s</p>' % x for x in t)
def h3(t): return '<h3>%s</h3>' % t
def box(k, lbl, body): return '<div class="box %s"><div class="lbl">%s</div>%s</div>' % (k, lbl, body if body.startswith('<') else '<p>%s</p>' % body)
def tip(l, b): return box('tip', l, b)
def life(b): return box('life', 'Gerçek hayattan', b)
def warn(b): return box('warn', 'Dikkat — sık yapılan hata', b)
def gorev(b):
    """“Görev: (1) … (2) … (3) …” metnini numaralı listeye çevirir."""
    import re
    par = re.split(r'\((\d)\)\s+', b)
    if len(par) >= 5 and par[1] == '1':
        giris = par[0].strip(); mad = [x.strip() for x in par[2::2]]
        if giris in ('Görev:', 'Görev'): giris = ''
        elif giris.startswith('Görev:'): giris = giris[6:].strip()
        return box('task', 'Görev', (p(giris) if giris else '') + ol(*mad))
    return box('task', 'Görev', b)
def ara(b): return box('verify', 'Ara kontrol', b)
def geldik(b): return box('tip', 'Buraya nasıl geldik?', b)
def kopru(b): return box('tip', 'Sonraki derse köprü', b)
def kst(n, t): return '<p class="kst"><span>%d</span>%s</p>' % (n, t)
def step(n, t): return '<div class="step"><span class="n">%d</span><div>%s</div></div>' % (n, t)
def ogretmene(html, ne='Örnek çözüm'):
    """yalnız öğretmen/admin girişinde görünen içerik; öğrenci PDF'inde çıkarılır, öğretmen PDF'inde kilit notu çıkarılır"""
    return '<div class="ogr">%s</div><!--/ogr--><p class="ogr-kilit">🔒 %s öğretmenin sınıfına açınca görünür.</p>' % (html, ne)
def ol(*items): return '<ol class="num">%s</ol>' % ''.join('<li>%s</li>' % i for i in items)
def tw(head, rows, widths=None):
    th = ''.join('<th%s>%s</th>' % ((' style="width:%s"' % widths[i]) if widths and widths[i] else '', h) for i, h in enumerate(head))
    return '<div class="tw"><table><tr>%s</tr>%s</table></div>' % (th, ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows))
def run(code, inp=()):
    """kodu çalıştırır; (çıktı, hata var mı) döndürür. input() çağrıları inp listesinden beslenir ve ekrandaki gibi yankılanır."""
    buf = io.StringIO(); it = iter(inp)
    def _input(m=''):
        v = next(it); print(str(m) + str(v)); return str(v)
    g = {'__name__': '__main__', 'input': _input}
    import os, tempfile, sys
    cwd = os.getcwd(); tmp = tempfile.mkdtemp(); os.chdir(tmp); sys.path.insert(0, tmp)
    try:
        with contextlib.redirect_stdout(buf): exec(compile(code, 'program.py', 'exec'), g)
        return buf.getvalue().rstrip('\n'), False
    except StopIteration: raise SystemExit('input için değer eksik:\n' + code)
    except BaseException as e:
        last = list(traceback.TracebackException(type(e), e, e.__traceback__).format_exception_only())[-1].strip()
        return (buf.getvalue() + last).strip('\n'), True
    finally:
        os.chdir(cwd); sys.path.remove(tmp)
def py(code, inp=(), name='ornek.py', show=True, expect_error=False):
    """çalıştırılabilir Python kutusu + gerçek çıktısı"""
    code = code.strip('\n'); out, err = run(code, inp)
    assert err == expect_error, ('BEKLENMEYEN ' + ('HATA' if err else 'BAŞARI') + ':\n' + code + '\n→ ' + out)
    s = '<div class="cli py"%s><div class="bar"><i></i><i></i><i></i><span>Python — %s</span></div><pre>%s</pre></div>' % ((' data-inp="%s"' % E(json.dumps(list(inp), ensure_ascii=False)).replace('"', '&quot;')) if inp else '', name, E(code))
    if show: s += '<div class="pyx%s"><span>%s</span><pre>%s</pre></div>' % (' err' if err else '', 'Hata mesajı' if err else 'Ekranda', E(out) if out else '(ekrana bir şey yazılmaz)')
    return s
def alg(lines, name='Algoritma'):
    """çalıştırılmayan düz blok: algoritma adımları, işlem önceliği çözümü"""
    return '<div class="cli alg"><div class="bar"><i></i><i></i><i></i><span>%s</span></div><pre>%s</pre></div>' % (name, E(lines.strip('\n')))
def kendin(q, a): return box('task', 'Şimdi kendin yap', p(q) + '<details class="kkq"><summary>Çözümü göster</summary>%s</details>' % a)
def merak(baslik, *parca): return '<details class="mrk"><summary><small>Meraklısına · isteğe bağlı bölüm</small>%s</summary><div><p class="mrkn">Bu bölüm dersin görevleri için gerekmez. Konuyu daha derin öğrenmek istersen oku; istemezsen sonraki derse geçebilirsin.</p>%s</div></details>' % (baslik, ''.join(parca))
def sira(q, a):
    """cevap yalnız öğretmende görünür (build.py 'ogr sr' kutusunu sira-<ders> grubuyla çözümlere taşır)"""
    return '<details class="kkq"><summary><b>Sıra sende:</b> %s</summary><div class="ogr sr">%s</div><!--/ogr--><p class="ogr-kilit">🔒 Cevabı öğretmenin sınıfına açınca görünür.</p></details>' % (q, a)
def quiz(q, opts, a, why):
    L = 'ABCD'; assert a in L[:len(opts)]
    return '<div class="quiz" data-a="%s"><div class="q"><b>%s</b></div>%s<div class="ans"><b>Cevap: %s</b> — %s</div></div>' % (a, q, ''.join('<button class="opt" data-l="%s"><span>%s</span><em>%s</em></button>' % (L[i], L[i], t) for i, t in enumerate(opts)), a, why)
def _sinav_sorusu(q):
    """sınav sorusu: öğrenci şıkka dokununca cevap açılmaz; cevap ve açıklama yalnız öğretmen girişinde (data-k: PDF cevap anahtarı)"""
    q = re.sub(r'<div class="quiz" data-a="(.)">', r'<div class="quiz sq" data-k="\1">', q)
    return re.sub(r'(<div class="ans">.*?</div>)(</div>)$', lambda m: ogretmene(m.group(1), 'Cevap') + m.group(2), q, flags=re.S)
def exam(note, qs, tasks):
    s = '<div class="note">%s Cevaplar öğretmenin sınıfına açınca görünür.</div><h3>Bölüm A — Kavram soruları</h3>' % note
    s += ''.join('<div class="exq"><div class="qn">%d</div>%s</div>' % (i + 1, _sinav_sorusu(q)) for i, q in enumerate(qs))
    return s + '<h3>Bölüm B — Uygulama görevleri</h3>' + ''.join(step(i + 1, t) for i, t in enumerate(tasks))
def foy(amac, adimlar, sorular, dk):
    s = '<div class="fhead"><span>Ad Soyad: <u></u></span><span>Sınıf / No: <u class="s"></u></span><span>Tarih: <u class="s"></u></span><span>Süre: <b>%d dk</b></span></div>' % dk
    s += p('<b>Amaç:</b> ' + amac) + h3('Yönerge') + ''.join(step(i + 1, t) for i, t in enumerate(adimlar))
    cz = [k for k, r in (('Akış şeması', r'(şema|akış)\S*\s+(\S+\s+)?çiz'), ('İz tablosu', r'iz tablosu')) if any(re.search(r, re.sub('<[^>]+>', '', t), re.I) for t in adimlar)]
    if cz: s += '<div class="cizalan"><small>%s alanı</small></div>' % ' / '.join(cz)   # yalnız baskıda görünür
    return s + h3('Sorular') + ''.join('<div class="fq"><p>%d. %s</p><div class="ln"></div><div class="ln"></div></div>' % (i + 1, q) for i, q in enumerate(sorular))
def sol(govde, cevaplar): return govde + h3('Soruların cevapları') + ''.join(step(i + 1, c) for i, c in enumerate(cevaplar))
def ders(num, title, body, ex=None, foyno=None, foy_title=None, foy_html=None, sol_html=None, dk=20, odev=None, teslim='Program dosyası (.py) ya da ekran görüntüsü'):
    d = {'num': num, 'title': title, 'html': body}
    if ex: d['ex_title'], d['ex'] = ex
    if foyno: d.update({'foy': foyno, 'foy_title': foy_title, 'foy_html': foy_html, 'sol_html': sol_html, 'foy_min': dk})
    d['_odev'] = {'g': odev, 't': teslim} if odev else None
    return d

# ───────── akış şeması (SVG) ─────────
def flow(nodes, cap=None):
    """nodes: ('s'|'e'|'io'|'p', metin) · ('if', koşul, [evet düğümleri], [hayır düğümleri]) · ('while', koşul, [gövde düğümleri])"""
    CX, W, H, G = 235, 168, 26, 18; o = []; y = [10]
    T = lambda x, yy, t, sz=7.2, w=500, c='#12202f', a='middle': '<text x="%.1f" y="%.1f" font-size="%s" font-weight="%d" fill="%s" text-anchor="%s">%s</text>' % (x, yy, sz, w, c, a, E(t))
    LN = lambda pts, arrow=True: '<polyline points="%s" fill="none" stroke="#5b6b7c" stroke-width="1.1"%s/>' % (' '.join('%.1f,%.1f' % q for q in pts), ' marker-end="url(#ok)"' if arrow else '')
    def shape(k, t, cx, yy, w=W):
        x = cx - w / 2
        if k in 'se': return '<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="13" fill="#12202f"/>' % (cx - 46, yy, 92, H) + T(cx, yy + 16.5, t, 7.4, 700, '#fff')
        if k == 'io': return '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="#e6f2f8" stroke="#0a7eae" stroke-width="1"/>' % (x + 10, yy, x + w, yy, x + w - 10, yy + H, x, yy + H) + T(cx, yy + 16.5, t)
        if k == 'p': return '<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="4" fill="#fdfefe" stroke="#5b6b7c" stroke-width="1"/>' % (x, yy, w, H) + T(cx, yy + 16.5, t)
        if k == 'd': return '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="#faf5e8" stroke="#b98a1f" stroke-width="1"/>' % (cx, yy, cx + w / 2, yy + 20, cx, yy + 40, cx - w / 2, yy + 20) + T(cx, yy + 23, t, 7.2, 700)
    def stack(items, cx, y0, w):
        yy = y0
        for i, (k, t) in enumerate(items):
            if i: o.append(LN([(cx, yy - G), (cx, yy)]))
            o.append(shape(k, t, cx, yy, w)); yy += H + G
        return yy - G
    first = True
    for n in nodes:
        if not first: o.append(LN([(CX, y[0] - G), (CX, y[0])]))
        first = False
        if n[0] in ('s', 'e', 'io', 'p'): o.append(shape(n[0], n[1], CX, y[0])); y[0] += H + G
        elif n[0] == 'if':
            _, cond, yes, no = n; top = y[0]; o.append(shape('d', cond, CX, top, 150)); by = top + 40 + G; R, Lx = CX + 148, CX - 148
            o.append(LN([(CX + 75, top + 20), (R, top + 20), (R, by)])); o.append(T(CX + 84, top + 15, 'Evet', 6.4, 700, '#256b42', 'start'))
            ey = stack(yes, R, by, 136)
            if no:
                o.append(LN([(CX - 75, top + 20), (Lx, top + 20), (Lx, by)])); o.append(T(CX - 84, top + 15, 'Hayır', 6.4, 700, '#a63a33', 'end')); ny = stack(no, Lx, by, 136)
            else: ny = by; o.append(T(CX - 84, top + 15, 'Hayır', 6.4, 700, '#a63a33', 'end')); o.append(LN([(CX - 75, top + 20), (Lx, top + 20)], False))
            jy = max(ey, ny) + G
            o.append(LN([(R, ey), (R, jy), (CX + 2, jy)])); o.append(LN([(Lx, ny if no else top + 20), (Lx, jy), (CX - 2, jy)])); y[0] = jy + G
            o.append(LN([(CX, jy), (CX, y[0])], False))
        elif n[0] == 'while':
            _, cond, body = n; top = y[0]; o.append(shape('d', cond, CX, top, 150)); by = top + 40 + G
            o.append(LN([(CX, top + 40), (CX, by)])); o.append(T(CX + 6, top + 52, 'Evet', 6.4, 700, '#256b42', 'start'))
            ey = stack(body, CX, by, W); Lx, R = CX - 128, CX + 128
            o.append(LN([(CX, ey), (CX, ey + 10), (Lx, ey + 10), (Lx, top + 20), (CX - 75, top + 20)]))
            o.append(T(CX + 84, top + 15, 'Hayır', 6.4, 700, '#a63a33', 'start')); jy = ey + 10 + G
            o.append(LN([(CX + 75, top + 20), (R, top + 20), (R, jy), (CX + 2, jy)])); y[0] = jy + G; o.append(LN([(CX, jy), (CX, y[0])], False))
    hgt = y[0] - G + 10
    svg = '<svg width="470pt" height="%dpt" viewBox="0 0 470 %d" xmlns="http://www.w3.org/2000/svg" font-family="Sat"><defs><marker id="ok" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 z" fill="#5b6b7c"/></marker></defs>%s</svg>' % (hgt, hgt, ''.join(o))
    return '<div class="fig">%s</div>' % svg + ('<p class="cap">%s</p>' % cap if cap else '')

# ───────── alıştırma bankası (kutulara cevap yazılır, uygulama kontrol eder) ─────────
def _var(v, gevsek=True):
    """kabul edilen yazımlar: 4.0 için 4,0 da; elle çözülen sorularda 4 de"""
    v = str(v); out = [v]
    if re.fullmatch(r'-?\d+\.\d+', v): out.append(v.replace('.', ','))
    if gevsek and re.fullmatch(r'-?\d+\.0', v): out.append(v[:-2])
    return out
def cikti(q, code, inp=(), acikla='', hata=False):
    """'Bu program ekrana ne yazar?' sorusu: cevap, kod gerçekten çalıştırılarak bulunur"""
    code = code.strip('\n'); out, err = run(code, inp); assert err == hata, (code, out)
    lines = [l for l in out.split('\n')] if not err else [out.split('\n')[-1].split(':')[0]]
    assert 1 <= len(lines) <= 4 and all(l.strip() for l in lines), ('çıktı 1–4 dolu satır olmalı', code, out)
    f = [['Hata türü' if err else ('Ekrana ne yazar?' if len(lines) == 1 else '%d. satır' % (i + 1)), _var(l.strip(), False)] for i, l in enumerate(lines)]
    box = '<div class="cli py"><div class="bar"><i></i><i></i><i></i><span>Python</span></div><pre>%s</pre></div>' % E(code)
    return {'q': q + box, 'f': f, 's': [acikla] if acikla else ['Kodu çalıştırıp satır satır izle.']}
def hesap(q, cevaplar, adimlar):
    """elle çözülen soru: cevaplar = [(etiket, değer), …]"""
    return {'q': q, 'f': [[e, _var(v)] for e, v in cevaplar], 's': list(adimlar)}
def seti(sid, ders_no, baslik, giris, sorular): return {'id': sid, 'lesson': ders_no, 'title': baslik, 'intro': giris, 'items': sorular}

# ───────── kısa ders kurucu (Seviye 3+) ─────────
_FOY = [0]
def foy_baslat(n): _FOY[0] = n
def mk(num, title, body, ex, ft, amac, adimlar, sorular, solcode, cevaplar, odev, solinp=(), dk=30, solhata=False, teslim='Program dosyası (.py) ya da ekran görüntüsü', solek=''):
    """ders + ikinci örnek + föy + çözüm + ödev; föy numarası sırayla verilir"""
    _FOY[0] += 1
    return ders(num, title, ''.join(body), ex=ex, foyno=_FOY[0], foy_title=ft, foy_html=foy(amac, adimlar, sorular, dk),
                sol_html=sol((py(solcode, inp=solinp, name='foy%02d.py' % _FOY[0], expect_error=solhata) if solcode else '') + solek, cevaplar), dk=dk, odev=odev, teslim=teslim)
def kod(code, name='Python'):
    """çalıştırma düğmesi olmayan kod kutusu (tarayıcıda çalışmayan örnekler: turtle, dosya yolu, git)"""
    return '<div class="cli alg"><div class="bar"><i></i><i></i><i></i><span>%s</span></div><pre>%s</pre></div>' % (name, E(code.strip('\n')))

# ───────── turtle: derlemede çizimi SVG'ye çevirir (tarayıcıda turtle çalışmaz) ─────────
def kaplumbaga(code, name='cizim.py', w=300, h=220):
    import math, types
    segs = []; st = {'x': 0.0, 'y': 0.0, 'a': 0.0, 'down': True, 'col': '#1f6feb', 'w': 2}
    REN = {'red': '#d1383d', 'blue': '#1f6feb', 'green': '#2f8f5b', 'orange': '#d0731b', 'purple': '#6d4fc2', 'black': '#222', 'yellow': '#d9a400', 'pink': '#d6489a'}
    def go(nx, ny):
        if st['down']: segs.append((st['x'], st['y'], nx, ny, st['col'], st['w']))
        st['x'], st['y'] = nx, ny
    def forward(d): go(st['x'] + d * math.cos(math.radians(st['a'])), st['y'] + d * math.sin(math.radians(st['a'])))
    def left(a): st['a'] += a
    def circle(r, extent=360):
        n = max(12, int(abs(extent) / 10)); adim = 2 * math.pi * abs(r) * abs(extent) / 360 / n
        for _ in range(n): left(extent / n / 2 * (1 if r > 0 else -1)); forward(adim); left(extent / n / 2 * (1 if r > 0 else -1))
    m = types.ModuleType('turtle')
    api = dict(forward=forward, fd=forward, backward=lambda d: forward(-d), bk=lambda d: forward(-d), left=left, lt=left, right=lambda a: left(-a), rt=lambda a: left(-a),
               penup=lambda: st.update(down=False), pu=lambda: st.update(down=False), up=lambda: st.update(down=False), pendown=lambda: st.update(down=True), pd=lambda: st.update(down=True), down=lambda: st.update(down=True),
               goto=lambda x, y=None: go(float(x), float(y)), setheading=lambda a: st.update(a=a), color=lambda c, *k: st.update(col=REN.get(c, c)), pencolor=lambda c: st.update(col=REN.get(c, c)),
               pensize=lambda n: st.update(w=n), width=lambda n: st.update(w=n), circle=circle, speed=lambda *a: None, done=lambda: None, mainloop=lambda: None, hideturtle=lambda: None, shape=lambda *a: None, bgcolor=lambda *a: None, title=lambda *a: None, begin_fill=lambda: None, end_fill=lambda: None, fillcolor=lambda *a: None)
    for k, v in api.items(): setattr(m, k, v)
    m.Turtle = lambda: m; m.Screen = lambda: m
    import sys; eski = sys.modules.get('turtle'); sys.modules['turtle'] = m
    try: exec(compile(code.strip('\n'), name, 'exec'), {'__name__': '__main__'})
    finally:
        if eski is not None: sys.modules['turtle'] = eski
        else: del sys.modules['turtle']
    xs = [v for s_ in segs for v in (s_[0], s_[2])] or [0]; ys = [v for s_ in segs for v in (s_[1], s_[3])] or [0]
    x0, x1, y0, y1 = min(xs) - 12, max(xs) + 12, min(ys) - 12, max(ys) + 12
    body = ''.join('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"/>' % (a, -b, c, -d, col, ww) for a, b, c, d, col, ww in segs)
    svg = '<svg viewBox="%.1f %.1f %.1f %.1f" style="max-width:%dpx;max-height:%dpx;width:100%%;background:#fff;border-radius:8px" xmlns="http://www.w3.org/2000/svg">%s</svg>' % (x0, -y1, x1 - x0, y1 - y0, w, h, body)
    return kod(code, 'Python — %s (turtle: kurulu Python’da çalışır)' % name) + '<div class="pyx"><span>Turtle penceresinde</span><div style="padding:10px;text-align:center">%s</div></div>' % svg

# ───────── "eksik kodu tamamla" ve "hatalı programı düzelt" (alıştırma bankası; derlemede doğrulanır) ─────────
def _kutu(code, ad='Python', k='py'):
    return '<div class="cli %s">' % k + '<div class="bar"><i></i><i></i><i></i><span>%s</span></div><pre>%s</pre></div>' % (ad, E(code))
def _cozum_kutu(code, inp=()):
    out, err = run(code, inp); assert not err, ('çözüm hata verdi', code, out)
    return '<div class="cli alg"><div class="bar"><i></i><i></i><i></i><span>Doğru program</span></div><pre>%s</pre></div><div class="pyx"><span>Ekranda</span><pre>%s</pre></div>' % (E(code), E(out) if out else '(ekrana bir şey yazılmaz)')
def tamamla(q, code, bosluklar, inp=(), acikla='', beklenen=None):
    """code içindeki her ____ bir boşluktur; bosluklar = [[kabul edilen cevaplar], …] (ilki doğru kodda kullanılır).
    Doğru program çalıştırılır; beklenen verilirse çıktısı ona eşit olmalı."""
    code = code.strip('\n'); n = code.count('____'); assert n == len(bosluklar) and n >= 1, ('boşluk sayısı', code)
    tam = code
    for b in bosluklar: tam = tam.replace('____', b[0], 1)
    out, err = run(tam, inp); assert not err, ('tamamlanmış kod hata verdi', tam, out)
    if beklenen is not None: assert out == beklenen.strip('\n'), ('beklenen çıktı tutmadı', tam, out)
    f = [[('Boşluk' if n == 1 else '%d. boşluk' % (i + 1)), [str(x) for x in b]] for i, b in enumerate(bosluklar)]
    return {'q': q + _kutu(code, 'Python — eksik kod'), 'f': f, 's': ([acikla] if acikla else []) + [_cozum_kutu(tam, inp)]}
def duzelt(q, code, satir, dogrular, inp=(), acikla=''):
    """code hatalı programdır; satir (1'den) hatalı satır, dogrular o satırın kabul edilen doğru hâlleri (ilki çözümde kullanılır).
    Hatalı program ya hata vermeli ya da düzeltilmiş programdan farklı çıktı vermeli."""
    code = code.strip('\n'); L = code.split('\n'); assert 1 <= satir <= len(L)
    girinti = L[satir - 1][:len(L[satir - 1]) - len(L[satir - 1].lstrip())]
    D = list(L); D[satir - 1] = girinti + dogrular[0].strip(); tam = '\n'.join(D)
    o1, e1 = run(code, inp); o2, e2 = run(tam, inp)
    assert not e2, ('düzeltilmiş kod hata verdi', tam, o2); assert e1 or o1 != o2, ('hatalı kod zaten doğru çalışıyor', code)
    numarali = '\n'.join('%2d  %s' % (i + 1, l) for i, l in enumerate(L))
    return {'q': q + _kutu(numarali, 'Python — hatalı program (satır numaralı)', 'alg'), 'f': [['Hatalı satır no', [str(satir)]], ['Satırın doğrusu', [d.strip() for d in dogrular]]],
            's': ([acikla] if acikla else []) + [_cozum_kutu(tam, inp)]}
