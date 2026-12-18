# -*- coding: utf-8 -*-
"""Python Usta derleyicisi: PT Usta kabuğunu (tools/kabuk.html) alır, içeriği (s1.py, s2.py, …) yerleştirir, Python'a göre uyarlar.
Kullanım: python3 build.py        → ../index.html üretir"""
import re, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
SRC = os.path.join(HERE, 'kabuk.html')   # PT Usta kabuğunun içeriği boşaltılmış kopyası (tools/kabuk_al.py yeniler)
OUT = os.path.join(HERE, '..', 'index.html')
import kit, s1, s2, s3, s4, s5, s6, s7, al, s4ek, s5ek, td_a, td_b, ekler, fg, fg_s1, fg_ornek, ornek_ek
SEVIYELER = [s1.SEVIYE, s2.SEVIYE, s3.SEVIYE, s4.SEVIYE, s5.SEVIYE, s6.SEVIYE, s7.SEVIYE]
SURUM = 20

D = {'levels': [], 'foys': [], 'cmd': '', 'ekler': [], 's6labs': [], 'labs13': [], 'practice': [], 'odev': {}, 'odev_sinav': {}}
nums = set(); foys = []; SIRA = []
EKO = dict(al.EK); EKO.update(s4ek.EK4); EKO.update(s5ek.EK5)
for S in SEVIYELER:
    L = dict(S); L['lessons'] = []
    for d in S['lessons']:
        d = ornek_ek.ekle(dict(d)); o = d.pop('_odev', None)
        assert d['num'] not in nums, d['num']; nums.add(d['num']); SIRA.append(d['num'])
        if o: o = dict(o); o['g'] = list(o['g']) + EKO.get(d['num'], []); D['odev'][d['num']] = o
        if 'foy' in d: foys.append(d['foy']); d['sol_html'] = kit.ogretmene(d['sol_html'], 'Föy çözümü')
        L['lessons'].append(d)
    D['levels'].append(L)
TUM = al.A + s4ek.A4 + s5ek.A5 + td_a.TD + td_b.TD
assert len({s['id'] for s in TUM}) == len(TUM), 'alıştırma seti kimliği tekrar ediyor'
assert {s['lesson'] for s in TUM} == nums, ('alıştırması olmayan ya da fazla ders', nums ^ {s['lesson'] for s in TUM})
assert all(any(s['lesson'] == n and s['id'].startswith('td') for s in TUM) for n in nums), 'tamamla/düzelt seti eksik ders var'
TUM.sort(key=lambda s: (SIRA.index(s['lesson']), s['id'].startswith('td')))   # ders sırası; her derste önce ana set, sonra tamamla/düzelt
D['practice'] = TUM
D['ekler'] = [e for e in ekler.EKLER if e['id'] != 'ek-atolye'] + [fg_s1.ODEV_KART, fg_ornek.KART] + [e for e in ekler.EKLER if e['id'] == 'ek-atolye']
FGD = os.path.join(HERE, '..', 'flowgorithm'); os.makedirs(FGD, exist_ok=True)   # Flowgorithm dosyaları (derlemede üretilir)
for _f in os.listdir(FGD):
    if _f.endswith('.fprg') and _f not in fg.DOSYALAR: os.remove(os.path.join(FGD, _f))
for _f, _x in fg.DOSYALAR.items(): open(os.path.join(FGD, _f), 'w', encoding='utf-8', newline='\r\n').write(_x); NAL = sum(len(s['items']) for s in D['practice'])
assert foys == list(range(1, len(foys) + 1)), ('föy numaraları sıralı değil', foys)

def _duz(x):
    x = re.sub(r'<code>(.*?)</code>', lambda q: '`' + q.group(1) + '`', x); return re.sub(r'<[^>]+>', '', x).replace('&lt;', '<').replace('&gt;', '>').replace('&amp;', '&')
HWA = {}
for L in D['levels']:
    for d in L['lessons']:
        o = D['odev'].get(d['num'])
        if not o: continue
        g = [_duz(x) for x in o['g']]; parca = [g[0:2], g[2:4], g[4:]]
        HWA[d['num']] = [{'lv': lv, 't': (_duz(d['title'])[:100] + ' — ' + lv.lower() + ' ödev'), 'a': 'Ders ' + d['num'] + ' konusunu pekiştirmek.', 'g': p, 'd': _duz(o.get('t', ''))}
                         for lv, p in zip(['Kolay', 'Orta', 'Zor'], parca) if p]
# ───────── öğretmene özel içerik sayfadan çıkar (sürüm 18–19): .ogr içi veritabanına (solutions tablosu) gider ─────────
# Sayfada yalnız yer tutucu <div class="ogr" data-cz="anahtar" data-g="grup"> kalır. Öğretmen/admin girişinde içerik Supabase'den
# okunur (RLS); öğretmen bir grubu (foy-N, sinav-N, proje-<ders>, ek-<kart>) kendi sınıfına açarsa o sınıfın onaylı öğrencileri de okur.
# cozum/pyusta-cozumler.json → süper admin Yönetim'den yükler; cozum/ git'e girmez. PDF ve test bu dosyayı kullanır.
import hashlib
CZ = {}; CZG = {}; SINAVK = {}
def _ayir(x, g):
    def f(m):
        k = hashlib.sha1((g + '|' + m.group(1)).encode('utf-8')).hexdigest()[:16]; CZ[k] = m.group(1); CZG[k] = g
        return '<div class="ogr" data-cz="%s" data-g="%s">Çözüm yükleniyor…</div><!--/ogr-->' % (k, g)
    return re.sub(r'<div class="ogr">(.*?)</div><!--/ogr-->', f, x, flags=re.S) if isinstance(x, str) else x
for L in D['levels']:
    SINAVK[str(L['n'])] = re.findall(r'class="quiz sq" data-k="(.)"', L['exam'])
    L['exam'] = _ayir(re.sub(r' data-k="."', '', L['exam']), 'sinav-%d' % L['n'])
    for d in L['lessons']:
        if d.get('sol_html'): d['sol_html'] = _ayir(d['sol_html'], 'foy-%d' % d['foy'])
        d['html'] = _ayir(d['html'], 'proje-' + d['num'])
for e in D['ekler']: e['html'] = _ayir(e['html'], e['id'] if e['id'].startswith('ek-') else 'ek-' + e['id'])
D['czk'] = sorted(CZ)
_dj = json.dumps(D, ensure_ascii=False)
assert 'class="ogr">' not in _dj, 'sayfada çözüm kaldı (yeni bir yerde ogretmene() kullanıldıysa build.py _ayir listesine ekle)'
os.makedirs(os.path.join(HERE, '..', 'cozum'), exist_ok=True)
json.dump({'app': 'py', 'surum': SURUM, 'rows': [{'k': k, 'g': CZG[k], 'h': v} for k, v in sorted(CZ.items())]}, open(os.path.join(HERE, '..', 'cozum', 'pyusta-cozumler.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
json.dump({'sinav': SINAVK}, open(os.path.join(HERE, '..', 'cozum', 'pdf-ek.json'), 'w', encoding='utf-8'), ensure_ascii=False)
# Şifreli paket (sürüm 20): süper admin dosya indirmeden, Yönetim'e "çözüm kodu"nu yapıştırarak yükler.
# cozum.bin = 12 bayt IV + AES-256-GCM şifreli JSON; herkese açık yayınlanır, anahtarsız işe yaramaz.
# Anahtar cozum/anahtar.json'da; içerik değişmedikçe aynı anahtar ve aynı paket kalır. Kod: python3 tools/cozum_kodu.py
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import base64 as _b64
_ham = json.dumps({'app': 'py', 'surum': SURUM, 'rows': [{'k': k, 'g': CZG[k], 'h': v} for k, v in sorted(CZ.items())]}, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
_oz = hashlib.sha256(json.dumps(sorted((k, CZG[k], v) for k, v in CZ.items()), ensure_ascii=False).encode('utf-8')).hexdigest()
_akd = os.path.join(HERE, '..', 'cozum', 'anahtar.json'); _bin = os.path.join(HERE, '..', 'cozum.bin')
_ak = json.load(open(_akd, encoding='utf-8')) if os.path.exists(_akd) else {}
if _ak.get('oz') != _oz or not os.path.exists(_bin):
    _key = os.urandom(32); _iv = os.urandom(12)
    open(_bin, 'wb').write(_iv + AESGCM(_key).encrypt(_iv, _ham, None))
    json.dump({'oz': _oz, 'kod': _b64.urlsafe_b64encode(_key).decode().rstrip('=')}, open(_akd, 'w', encoding='utf-8'))
    print('YENİ ÇÖZÜM KODU üretildi (python3 tools/cozum_kodu.py) — süper admin Yönetim’den yeniden yüklemeli')
h = open(SRC, encoding='utf-8').read()
h, k = re.subn(r'(?<=<script type="application/json" id="hwarsiv">)\{\}(?=</script>)', lambda _: json.dumps(HWA, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'), h, count=1); assert k == 1
m = re.search(r'(<script type="application/json" id="bookdata">)(.*?)(</script>)', h, re.S)
h = h[:m.start(2)] + json.dumps(D, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + h[m.end(2):]
def rep(a, b, n=1):
    global h
    assert h.count(a) >= 1, a[:70]; h = h.replace(a, b) if n == 0 else h.replace(a, b, n)
def rsub(pat, b):
    global h
    h, k = re.subn(pat, lambda _: b, h, count=1, flags=re.S); assert k == 1, pat[:70]
nl, nf = len(nums), len(foys)
rep("+(L.n===7?' ve hazırlık':'')", '')
rep("t.push(['cozum-'+x.foy,'Çözüm',0]);", "t.push(['cozum-'+x.foy,teacherOn()?'Çözüm':'🔒 Çözüm',0]);")
CZCARD = ("h+='<div class=\"cls\" id=\"czCard\"><h3 style=\"margin:0 0 4px\">Öğretmen çözümleri</h3><p class=\"sk-mut\" style=\"margin:0 0 8px;font-size:13.5px\">Ödev, proje, föy ve sınav çözümleri sayfanın içinde değil, veritabanında durur; öğretmenler ve süper admin okur, öğrenci yalnız öğretmeninin sınıfına açtıklarını görür. Kitap güncellenince sana verilen <b>çözüm kodunu</b> aşağıya yapıştırıp <b>Kodla yükle</b>’ye bas.</p><p id=\"czSt\" style=\"margin:0 0 8px\">Denetleniyor…</p><div style=\"display:flex;gap:6px;flex-wrap:wrap;margin:0 0 8px\"><input id=\"czKey\" placeholder=\"Çözüm kodu\" autocomplete=\"off\" spellcheck=\"false\" style=\"flex:1;min-width:200px;font:inherit;padding:8px 10px;border:1px solid var(--line);border-radius:10px;background:transparent;color:inherit\"><button type=\"button\" class=\"pill-btn\" id=\"czKeyBtn\">Kodla yükle</button></div><p class=\"sk-mut\" style=\"margin:0 0 6px;font-size:13px\">Ya da çözüm dosyası varsa:</p><label class=\"pill-btn\" style=\"cursor:pointer\">Çözüm dosyasını yükle<input type=\"file\" accept=\".json,.txt,application/json,text/plain\" id=\"czUp\" hidden></label></div>';")
CZJS = ("  (async function(){ var st=$('#czSt',view); if(!st) return; var need=D.czk||[];"
        " var r=await ACC.sb.from('solutions').select('k').eq('app',APP);"
        " if(r.error){ st.innerHTML='<b style=\"color:var(--bad)\">Çözüm tablosu yok.</b> Önce veritabanı güncellemesini (göç 10) çalıştır.'; return }"
        " var have={}; (r.data||[]).forEach(function(x){have[x.k]=1}); var eks=need.filter(function(k){return !have[k]}).length;"
        " st.innerHTML=eks?'<b style=\"color:var(--bad)\">'+eks+' çözüm eksik</b> (sunucuda '+(r.data||[]).length+', bu sürüm '+need.length+' bekliyor). Sana verilen çözüm kodunu yapıştırıp Kodla yükle’ye bas.':'<b style=\"color:var(--ok)\">Güncel.</b> '+need.length+' çözüm sunucuda.' })();\n"
        "  async function czPut(j){ if(!j||j.app!==APP||!Array.isArray(j.rows)||!j.rows.length){ toast('Bu, bu kitabın çözümleri değil'); return }"
        " var st=$('#czSt',view); st.innerHTML='<span class=\"spin\" aria-hidden=\"true\"></span>Yükleniyor…';"
        " var x=await ACC.sb.rpc('put_solutions',{p_app:APP,p_rows:j.rows});"
        " if(x.error){ toast(/put_solutions|function/.test(x.error.message||'')?'Önce veritabanı güncellemesini (göç 11) çalıştır':errTr(x.error)); adminPage(); return }"
        " toast(x.data+' çözüm yüklendi'); czReset(); adminPage() }\n"
        "  var czu=$('#czUp',view); if(czu) czu.addEventListener('change',async function(){ var f=this.files[0]; if(!f) return; var j;"
        " try{ j=JSON.parse(await f.text()) }catch(e){ toast('Dosya okunamadı (JSON değil)'); return } this.value=''; czPut(j) });\n"
        "  var czk=$('#czKeyBtn',view); if(czk) czk.addEventListener('click',async function(){ var kv=($('#czKey',view).value||'').replace(/\\s+/g,''); if(!kv){ toast('Önce çözüm kodunu yapıştır'); return }"
        " var st=$('#czSt',view), j; st.innerHTML='<span class=\"spin\" aria-hidden=\"true\"></span>Şifre çözülüyor…';"
        " try{ var b=kv.replace(/-/g,'+').replace(/_/g,'/'); while(b.length%4) b+='='; var raw=Uint8Array.from(atob(b),function(c){return c.charCodeAt(0)});"
        " var r=await fetch('cozum.bin',{cache:'no-store'}); if(!r.ok) throw new Error('paket'); var buf=new Uint8Array(await r.arrayBuffer());"
        " var key=await crypto.subtle.importKey('raw',raw,{name:'AES-GCM'},false,['decrypt']);"
        " j=JSON.parse(new TextDecoder().decode(await crypto.subtle.decrypt({name:'AES-GCM',iv:buf.slice(0,12)},key,buf.slice(12)))) }"
        " catch(e){ toast('Kod tutmadı: kodu eksiksiz yapıştırdığından emin ol (kod bu sürüme ait olmalı)'); adminPage(); return }"
        " czPut(j) });\n")

rep("function renderAcc(){", "function renderAcc(){document.body.classList.toggle('ogrt',teacherOn()); if(!window.CZ_TEST){ var czu=ACC&&ACC.user?ACC.user.id:null; if(czu!==CZU){ CZU=czu; czReset() } czFill(document.getElementById('view')) }")
rep("function enhance(root){", 'var CZ=null,CZL=null,CZT=0,CZU=null,CZR=null,CZRL=null;\nfunction czStu(){return !!(ACC&&ACC.sb&&ACC.profile&&ACC.profile.role===\'student\'&&ACC.profile.approved)}\nfunction czOgrt(){return teacherOn()||!!window.CZ_TEST}\nfunction czOn(){return czOgrt()||czStu()}\nfunction czLoad(){\n  if(CZ||CZL) return; if(window.CZ_TEST){CZ=window.CZ_TEST; czFill(document.getElementById(\'view\')); return}\n  if(!czOn()||!ACC||!ACC.sb) return;\n  CZL=ACC.sb.from(\'solutions\').select(\'k,html\').eq(\'app\',APP).then(function(r){ CZL=null; CZT=Date.now();\n    if(r.error) CZ={__err:/solutions|relation|schema|exist|grp/i.test(r.error.message||\'\')?\'Çözümler sunucudan alınamadı: önce veritabanı güncellemesini (göç 11) çalıştır ve Yönetim’den çözüm dosyasını yükle.\':\'Çözümler alınamadı: \'+errTr(r.error)};\n    else { CZ={}; (r.data||[]).forEach(function(x){CZ[x.k]=x.html}) }\n    czFill(document.getElementById(\'view\')) });\n}\nfunction czFill(root){\n  if(!root||!czOn()) return;\n  if(!window.CZ_TEST&&ACC.profile&&ACC.profile.role===\'teacher\') czBars(root);\n  var el=$$(\'.ogr[data-cz]:not([data-ok])\',root); if(!el.length) return;\n  if(CZ&&!czOgrt()&&Date.now()-CZT>60000) CZ=null;\n  if(!CZ){czLoad(); return}\n  el.forEach(function(e){ var h=CZ[e.getAttribute(\'data-cz\')];\n    if(h){ e.setAttribute(\'data-ok\',\'1\'); e.innerHTML=h; e.classList.add(\'ogr-acik\'); enhance(e) }\n    else if(czOgrt()){ e.setAttribute(\'data-ok\',\'1\'); e.innerHTML=\'<p class="ogr-yok">\'+(CZ.__err||\'Bu çözüm sunucuda yok ya da eski. Süper admin Yönetim sayfasından güncel çözüm dosyasını yüklemeli.\')+\'</p>\' } });\n}\nfunction czReset(){ CZ=null; CZR=null; $$(\'.ogr[data-ok],.ogr.ogr-acik\').forEach(function(e){e.removeAttribute(\'data-ok\'); e.classList.remove(\'ogr-acik\'); e.textContent=\'Çözüm yükleniyor…\'}); $$(\'.czbar\').forEach(function(b){b.parentNode.removeChild(b)}) }\nfunction czRelLoad(){\n  if(CZR||CZRL||!ACC.user) return;\n  CZRL=Promise.all([ACC.sb.from(\'classes\').select(\'id,name\').eq(\'teacher_id\',ACC.user.id).eq(\'app\',APP).order(\'name\'), ACC.sb.from(\'solution_release\').select(\'class_id,grp\')]).then(function(q){ CZRL=null;\n    CZR={cls:q[0].data||[], rel:{}, err:q[1].error||q[0].error};\n    (q[1].data||[]).forEach(function(x){(CZR.rel[x.grp]=CZR.rel[x.grp]||{})[x.class_id]=1});\n    czBars(document.getElementById(\'view\')) });\n}\nfunction czBarHtml(g){\n  if(CZR.err) return \'<b>🔓 Sınıfına açma</b> için önce veritabanı güncellemesini (göç 11) çalıştırmak gerekiyor.\';\n  if(!CZR.cls.length) return \'<b>🔓 Sınıfına açma:</b> henüz sınıfın yok (Sınıflarım’dan sınıf aç).\';\n  return \'<b>🔓 Bu çözümü sınıfına aç:</b> \'+CZR.cls.map(function(c){var on=CZR.rel[g]&&CZR.rel[g][c.id]; return \'<button type="button" class="czb\'+(on?\' on\':\'\')+\'" data-c="\'+c.id+\'" data-g="\'+g+\'">\'+esc(c.name)+\': \'+(on?\'açık ✓\':\'kapalı\')+\'</button>\'}).join(\'\')+\'<small>Açtığın sınıfın onaylı öğrencileri bu çözümü görür; istediğin zaman kapatabilirsin.</small>\';\n}\nfunction czBars(root){\n  if(!CZR){czRelLoad(); return}\n  var seen={}; $$(\'.ogr[data-g]\',root).forEach(function(e){ var g=e.getAttribute(\'data-g\'); if(seen[g]) return; seen[g]=1;\n    if($(\'.czbar[data-g="\'+g+\'"]\',document.getElementById(\'view\')||document)) return;\n    var b=document.createElement(\'div\'); b.className=\'czbar\'; b.setAttribute(\'data-g\',g); b.innerHTML=czBarHtml(g);\n    var card=e.closest(\'details.card\'), at=e.closest(\'.exq\')||e;\n    if(card&&/^ek-/.test(g)){ var sm=$(\'summary\',card); sm.parentNode.insertBefore(b,sm.nextSibling) } else at.parentNode.insertBefore(b,at) });\n}\ndocument.addEventListener(\'click\',async function(ev){ var t=ev.target.closest&&ev.target.closest(\'.czb\'); if(!t||t.disabled) return;\n  var g=t.getAttribute(\'data-g\'), c=t.getAttribute(\'data-c\'), on=!(CZR.rel[g]&&CZR.rel[g][c]); t.disabled=true;\n  var x=await ACC.sb.rpc(\'release_solution\',{p_class:c,p_grp:g,p_on:on}); t.disabled=false;\n  if(x.error){ toast(/release_solution|function/.test(x.error.message||\'\')?\'Önce veritabanı güncellemesini (göç 11) çalıştır\':errTr(x.error)); return }\n  (CZR.rel[g]=CZR.rel[g]||{}); if(on) CZR.rel[g][c]=1; else delete CZR.rel[g][c];\n  $$(\'.czbar[data-g="\'+g+\'"]\').forEach(function(b){b.innerHTML=czBarHtml(g)});\n  toast(on?\'Çözüm sınıfa açıldı\':\'Çözüm sınıfa kapatıldı\') });\nfunction enhance(root){czFill(root);')
rep("h+='<div class=\"stat\"><div><b>'+n('student')", CZCARD + "h+='<div class=\"stat\"><div><b>'+n('student')")
rep("  $$('[data-role]',view).forEach(", CZJS + "  $$('[data-role]',view).forEach(")
rep("function strip(h){return h.replace(", "function strip(h){return h.replace(/<div class=\"ogr\"[^>]*>[\\s\\S]*?<\\/div><!--\\/ogr-->/g,' ').replace(")
h = h.replace(r'(\d)-(\d)$/', r'(\d)-(\d+)$/'); assert h.count(r'(\d)-(\d+)$/') == 6   # 5.10 gibi iki basamaklı ders numaraları
rep("var APP='pt'", "var APP='py'")            # hesaplar açık; PT Usta hesaplarından ayrı (süper admin ortak)
rep("if(SW&&'serviceWorker' in navigator", "if(false&&'serviceWorker' in navigator")   # sw.js yok
rsub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Python ile sıfırdan programlama: bol örnekli dersler, atölye föyleri, çözümler ve seviye sınavları.">')
rep('PT Usta — Packet Tracer Eğitim Kitabı', 'Python Usta — Python Eğitim Kitabı', 0)
rep('PT Usta', 'Python Usta', 0); rep("'ptusta-", "'pyusta-", 0)
rep('Packet Tracer eğitim kitabı', 'Python eğitim kitabı', 0)
rep('Subnetting ve adresleme alıştırmaları', 'Alıştırmalar', 0); rep('Subnetting alıştırmaları', 'Alıştırmalar', 0); rep("['#komutlar','Komut kütüphanesi','komutlar'],['#ekler','Hızlı başvuru ve ekler','ekler'],['#lab-kartlari','Lab kartları','lab-kartlari'],", "['#ekler','Öğretmen ekleri ve atölye','ekler'],")
rep("<h1>Hızlı başvuru ve ekler</h1></header>", "<h1>Öğretmen ekleri ve atölye</h1><p>Ders kazanımları, süre planı, proje değerlendirme ölçeği ve kurulu Python’da yapılacak isteğe bağlı atölye. Kartı açmak için başlığına dokun.</p></header>")
rep("'ekler':'Hızlı başvuru ve ekler'", "'ekler':'Öğretmen ekleri ve atölye'")
rsub(r'<section class="hero"><h1>.*?</p></section>', '<section class="hero"><h1>Python ile sıfırdan programlama</h1><p>%d seviye, %d ders. Her dersin örnekleri sayfanın içinde çalışır; her dersin bir atölye föyü var (föy çözümleri öğretmen girişinde). Aşağıdaki panelde her kutu bir derstir; tamamladıkların yeşil yanar.</p></section>' % (len(SEVIYELER), nl))
rsub(r'<div class="quick">.*?</div>\';', '<div class="quick"><a href="#notlar"><b>Notlarım</b><span>Sayfalara yazdığın kendi notların, tek yerde.</span></a><a href="#alistirmalar"><b>Alıştırmalar</b><span>%d çözümlü soru: cevabını yaz, uygulama kontrol etsin.</span></a><a href="#foyler"><b>Atölye föyleri</b><span>%d föy; yönergeler ve sorular (çözümler öğretmen girişinde).</span></a><a href="#sinavlar"><b>Seviye sınavları</b><span>Her seviyenin sonunda kavram soruları ve uygulama görevleri.</span></a></div>\';' % (NAL, nf))
rep('Packet Tracer’da yap ve .pkt dosyasını kaydet', 'Python’da yaz, çalıştır ve .py dosyasını kaydet', 0)
rep("/* 'pt' = Python Usta, 'py' = Python Usta", "/* 'pt' = PT Usta, 'py' = Python Usta")
rep('<b>Föy</b> seni Packet Tracer’da tek başına çalıştırır', '<b>Föy</b> sana tek başına program yazdırır')
rsub(r'<h3>Hesaplar</h3><p>.*?</p>', '<h3>Kod kutuları</h3><p>Kod kutularındaki <b>▶ Çalıştır</b> düğmesi kodu bu sayfanın içinde çalıştırır; kutuya tıklayıp kodu değiştirebilirsin. İlk çalıştırmada Python hazırlanır, birkaç saniye sürer. Bilgisayarında Python kuruluysa aynı kodu IDLE’da da çalıştırabilirsin.</p><h3>Hesaplar</h3><p>Öğretmenin bir sınıf açar ve sana bir katılım kodu verir; “Öğrenci kaydı” sekmesinden bu kodla kaydol. Öğretmenin onaylayınca ilerlemen, ödevlerin ve sözlü notların hesabına kaydedilir. Python Usta hesapları PT Usta hesaplarından ayrıdır; PT Usta’daki kullanıcı adınla burada giremezsin, burada ayrı kayıt olursun.</p>')
h = re.sub(r'(<meta (?:name|property)="[^"]*" content=")[^"]*Packet Tracer[^"]*(">)', lambda q: q.group(1) + 'Python ile sıfırdan programlama: bol örnekli dersler, atölye föyleri, çözümler ve seviye sınavları.' + q.group(2), h)
h = re.sub(r'<span id="appv">[^<]*</span>', '<span id="appv">sürüm %d</span>' % SURUM, h)
CSS = '''<style>/*py*/.quiz.sq .ogr .ans{display:block}.quiz.sq .ogr-kilit{display:none}.ogr-yok{color:var(--bad);font-size:14px}.ogr.ogr-acik{display:block}.ogr.ogr-acik+.ogr-kilit{display:none}.czbar{border:1px dashed var(--lv);border-radius:10px;padding:8px 10px;margin:10px 0;font-size:13.5px;display:flex;flex-wrap:wrap;gap:6px;align-items:center}.czbar small{flex-basis:100%;color:var(--muted)}.czb{border:1px solid var(--line);border-radius:8px;padding:4px 10px;background:transparent;color:inherit;cursor:pointer;font:inherit}.czb.on{background:var(--ok);border-color:var(--ok);color:#fff}.quiz.sq .opt{cursor:default}.ogr{display:none}body.ogrt .ogr{display:block}body.ogrt .ogr-kilit{display:none}.ogr-kilit{font-size:13px;color:var(--ink2);border:1px dashed var(--line);border-radius:10px;padding:8px 12px;margin:10px 0}.box h4.dfo{margin:16px 0 4px;font-size:15px}.box h4.dfo:first-of-type{margin-top:6px}.fgp{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:14px;align-items:start;margin:10px 0 16px}.fgp>div>.fig,.fgp>div>.cli,.fgp>.fgw{margin:0}.fgp>div>.fig{margin-bottom:6px}.fgw{border:1px solid var(--line);border-radius:12px;background:var(--panel);margin:10px 0 16px;overflow:hidden}.fgh{display:flex;flex-wrap:wrap;gap:4px 10px;align-items:baseline;padding:8px 12px;border-bottom:1px solid var(--line)}.fgh b{font-size:11px;letter-spacing:.08em;color:#7a52c7}.fgh span{font-weight:700;font-size:14px}.fgh small{margin-left:auto;color:var(--muted);font:12px var(--mono)}.fgs{background:#fff;padding:8px;text-align:center}.fgs svg{vertical-align:top;margin:4px 6px}@media (max-width:640px){.fgs{overflow-x:auto;-webkit-overflow-scrolling:touch}.fgs svg{max-width:none!important}}.fgs svg{display:inline-block}.fgc{margin:0;padding:8px 12px;font-size:13px;color:var(--ink2);overflow-wrap:anywhere}.fgd>div .fgw{margin:12px 0}.pq{min-width:0;overflow-wrap:anywhere}.pq .cli{max-width:100%}.pq .cli pre,.cli.py pre,.cli.alg pre{overflow-x:auto}.cli.py pre{white-space:pre;outline:none;min-height:1.4em}.cli.alg pre{white-space:pre}.cli .pyrun{margin-left:auto;margin-right:6px;border:0;border-radius:6px;background:#2f8f5b;color:#fff;font:600 12px/1 inherit;padding:6px 10px;cursor:pointer}.cli .pyrun[disabled]{opacity:.6;cursor:wait}
.pyo{margin:-6px 0 14px;border:1px solid var(--line);border-radius:0 0 10px 10px;background:var(--panel);padding:8px 12px}.pyo b{font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}.pyo pre{margin:4px 0 0;white-space:pre-wrap;font-size:13px}.pyo.err pre{color:var(--warn-i)}
.pyx{margin:-6px 0 14px;border-left:3px solid var(--line2);padding:2px 0 2px 12px}.pyx span{font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}.pyx pre{margin:2px 0 0;font-size:13px;white-space:pre-wrap}.pyx.err{border-left-color:var(--warn-b)}.pyx.err pre{color:var(--warn-i)}</style>'''
JS = r'''<script>/*py*/(function(){var PY=null,loading=null;
function load(){if(PY)return Promise.resolve(PY);if(loading)return loading;loading=new Promise(function(ok,no){var s=document.createElement('script');s.src='py/pyodide.js';s.onload=function(){loadPyodide().then(function(p){PY=p;ok(p)},no)};s.onerror=function(){loading=null;no(new Error('Python yüklenemedi. Bu sayfa bir site adresinden açılmalı; internet bağlantını kontrol et.'))};document.head.appendChild(s)});return loading}
function run(box,btn){var code=box.querySelector('pre').innerText.replace(/\u00a0/g,' ');var o=box.nextElementSibling;if(!o||!o.classList.contains('pyo')){o=document.createElement('div');o.className='pyo';box.parentNode.insertBefore(o,box.nextSibling)}
o.className='pyo';o.innerHTML='<b>Çıktı</b><pre>Python hazırlanıyor… (ilk çalıştırmada birkaç saniye sürer)</pre>';btn.disabled=true;
load().then(function(p){var out=[];
try{p.runPython('import builtins,js,sys,io\nsys.stdout=io.StringIO()\ndef _inp(m=""):\n    r=js.prompt(str(m))\n    r="" if r is None else r\n    print(str(m)+r)\n    return r\nbuiltins.input=_inp');try{p.runPython(code,{globals:p.toPy({__name__:'__main__'})})}finally{var v=String(p.runPython('sys.stdout.getvalue()')).replace(/\n+$/,'');if(v)out.push(v)}o.querySelector('pre').textContent=out.join('\n')||'(ekrana bir şey yazılmadı)'}
catch(e){var L=String(e.message||e).trim().split('\n');var k=L.findIndex(function(x){return /File "<exec>"/.test(x)});o.className='pyo err';o.querySelector('b').textContent='Hata';o.querySelector('pre').textContent=(out.length?out.join('\n')+'\n':'')+(k>=0?L.slice(k):L.slice(-3)).join('\n').replace(/File "<exec>", /g,'')}
btn.disabled=false},function(e){o.className='pyo err';o.querySelector('pre').textContent=e.message;btn.disabled=false})}
function arm(){document.querySelectorAll('.cli.py').forEach(function(b){if(b.dataset.py)return;b.dataset.py=1;var pre=b.querySelector('pre');pre.contentEditable='plaintext-only';if(pre.contentEditable!=='plaintext-only')pre.contentEditable='true';pre.spellcheck=false;
var btn=document.createElement('button');btn.className='pyrun';btn.type='button';btn.textContent='▶ Çalıştır';btn.onclick=function(){run(b,btn)};var bar=b.querySelector('.bar');bar.style.display='flex';bar.style.alignItems='center';bar.appendChild(btn)})}
new MutationObserver(arm).observe(document.documentElement,{childList:true,subtree:true});document.addEventListener('DOMContentLoaded',arm)})();</script>'''
h = h.replace('</head>', CSS + '</head>', 1); i = h.rfind('</body>'); h = h[:i] + JS + h[i:]
open(OUT, 'w', encoding='utf-8').write(h)
print('pythonusta/index.html yazıldı:', len(h), '| seviye', len(SEVIYELER), 'ders', nl, 'föy', nf, 'ödev', sum(len(o['g']) for o in D['odev'].values()), 'alıştırma', NAL, '| PT kalıntısı:', h.count('Packet Tracer'), h.count('ptusta'))
