# -*- coding: utf-8 -*-
"""Seviye 1 (1.3–1.5) akış şemalarının Flowgorithm çözümleri. Her program derlemede örnek girdilerle çalıştırılıp doğrulanır;
.fprg dosyaları build.py tarafından flowgorithm/ klasörüne yazılır."""
from fg import fg, ikili, coz
from kit import p, h3, tw, ogretmene
I, R = 'Integer', 'Real'
def dec(t, ad): return ('dec', t, ad)
def gir(v): return ('in', v)
def yaz(e): return ('out', e)
def ata(v, e): return ('set', v, e)
def ise(k, a, b=()): return ('if', k, list(a), list(b))
def dongu(k, *g): return ('while', k, list(g))

F = {}
def f(k, baslik, nodes, testler, not_=''): F[k] = fg(k, baslik, nodes, testler, not_); return F[k]

# ───────── 1.3 sıralı şemalar ─────────
f('1-3-sekil-1', 'Bir sayının karesi', [dec(I, 'a, kare'), gir('a'), ata('kare', 'a * a'), yaz('kare')], [([5], ['25']), ([12], ['144'])])
f('1-3-sekil-2', 'İki sayının çarpımı', [dec(I, 'sayi1, sayi2, carpim'), gir('sayi1'), gir('sayi2'), ata('carpim', 'sayi1 * sayi2'), yaz('carpim')], [([6, 7], ['42'])])
SEKIL3 = [dec(I, 'not1, not2'), dec(R, 'ortalama'), gir('not1'), gir('not2'), ata('ortalama', '(not1 + not2) / 2'), yaz('"Ortalama=" & ortalama')]
f('1-3-sekil-3', 'İki yazılının ortalaması', SEKIL3, [([70, 90], ['Ortalama=80']), ([45, 50], ['Ortalama=47.5'])])
f('1-3-sekil-4', 'Dikdörtgenin alanı ve çevresi', [dec(I, 'kenar1, kenar2, alan, cevre'), gir('kenar1'), gir('kenar2'), ata('alan', 'kenar1 * kenar2'), ata('cevre', '2 * (kenar1 + kenar2)'), yaz('"Alan=" & alan'), yaz('"Çevre=" & cevre')], [([3, 5], ['Alan=15', 'Çevre=16'])], 'kenarlar 3.5 ve 5.2 gibi ondalıklı girilebilecekse Integer yerine <b>Real</b> tanımlanır; Integer değişkene ondalıklı sayı girilemez')
f('1-3-kendin', 'Üç sayının toplamı ve ortalaması', [dec(I, 'a, b, c, toplam'), dec(R, 'ort'), gir('a'), gir('b'), gir('c'), ata('toplam', 'a + b + c'), ata('ort', 'toplam / 3'), yaz('"Toplam=" & toplam'), yaz('"Ortalama=" & ort')], [([10, 20, 60], ['Toplam=90', 'Ortalama=30'])])
f('1-3-gorev-1', 'Karenin alanı ve çevresi', [dec(I, 'kenar, alan, cevre'), gir('kenar'), ata('alan', 'kenar * kenar'), ata('cevre', '4 * kenar'), yaz('"Alan=" & alan'), yaz('"Çevre=" & cevre')], [([5], ['Alan=25', 'Çevre=20'])])
f('1-3-gorev-2', 'Fiyat ve adetten tutar', [dec(I, 'fiyat, adet, tutar'), gir('fiyat'), gir('adet'), ata('tutar', 'fiyat * adet'), yaz('"Tutar=" & tutar')], [([15, 4], ['Tutar=60'])])
f('1-3-ornek', 'Santigrattan Fahrenhayta', [dec(R, 'c, f'), gir('c'), ata('f', 'c * 9 / 5 + 32'), yaz('f')], [([20], ['68']), ([100], ['212'])])
f('1-3-foy-1', 'Bir sayının iki katı', [dec(I, 'sayi, iki_kat'), gir('sayi'), ata('iki_kat', 'sayi * 2'), yaz('iki_kat')], [([7], ['14'])])
f('1-3-foy-2', 'Toplam ve fark', [dec(I, 'a, b, toplam, fark'), gir('a'), gir('b'), ata('toplam', 'a + b'), ata('fark', 'a - b'), yaz('"Toplam=" & toplam'), yaz('"Fark=" & fark')], [([9, 4], ['Toplam=13', 'Fark=5'])])
f('1-3-foy-3', 'Dairenin alanı', [dec(R, 'r, alan'), gir('r'), ata('alan', '3.14 * r * r'), yaz('alan')], [([10], ['314'])])
f('1-3-odev-1', 'Kilometreden metreye', [dec(R, 'km, metre'), gir('km'), ata('metre', 'km * 1000'), yaz('metre')], [([2.5], ['2500'])])
f('1-3-odev-2', 'Üç yazılının ortalaması', [dec(I, 'not1, not2, not3'), dec(R, 'ort'), gir('not1'), gir('not2'), gir('not3'), ata('ort', '(not1 + not2 + not3) / 3'), yaz('"Ortalama=" & ort')], [([50, 70, 90], ['Ortalama=70'])])
f('1-3-odev-3', 'Haftalık kazanç', [dec(I, 'saat_ucreti, saat, kazanc'), gir('saat_ucreti'), gir('saat'), ata('kazanc', 'saat_ucreti * saat'), yaz('"Kazanç=" & kazanc')], [([120, 40], ['Kazanç=4800'])])
f('1-3-ek-1', 'Dikdörtgenler prizmasının hacmi', [dec(I, 'a, b, c, hacim'), gir('a'), gir('b'), gir('c'), ata('hacim', 'a * b * c'), yaz('"Hacim=" & hacim')], [([2, 3, 4], ['Hacim=24'])])
f('1-3-ek-2', 'TL’den dolara', [dec(R, 'tl, kur, dolar'), gir('tl'), gir('kur'), ata('dolar', 'tl / kur'), yaz('dolar')], [([700, 35], ['20'])])

# ───────── 1.4 karar ─────────
f('1-4-sekil-5', 'İki sayıdan büyüğü', [dec(I, 'sayi1, sayi2, sonuc'), gir('sayi1'), gir('sayi2'), ise('sayi1 > sayi2', [ata('sonuc', 'sayi1')], [ata('sonuc', 'sayi2')]), yaz('"Sonuç=" & sonuc')], [([8, 3], ['Sonuç=8']), ([2, 9], ['Sonuç=9'])])
f('1-4-sekil-6', 'Geçti mi, kaldı mı?', [dec(I, 'not1, not2'), dec(R, 'ortalama'), gir('not1'), gir('not2'), ata('ortalama', '(not1 + not2) / 2'), ise('ortalama >= 50', [yaz('"Geçtiniz"')], [yaz('"Kaldınız"')])], [([40, 60], ['Geçtiniz']), ([30, 50], ['Kaldınız'])])
f('1-4-sekil-7', 'Yalnızca True dalında iş', [dec(I, 'yas'), gir('yas'), ise('yas < 18', [yaz('"Veli izni gerekir"')]), yaz('"Kayıt alındı"')], [([12], ['Veli izni gerekir', 'Kayıt alındı']), ([20], ['Kayıt alındı'])])
SICAK = [dec(I, 'sicaklik'), gir('sicaklik'), ise('sicaklik >= 100', [yaz('"Gaz"')], [ise('sicaklik > 0', [yaz('"Sıvı"')], [yaz('"Katı"')])])]
f('1-4-sicaklik', 'Suyun hâli: iç içe karar', SICAK, [([120], ['Gaz']), ([25], ['Sıvı']), ([-5], ['Katı'])])
f('1-4-ve', 'Tek soruda iki koşul (and)', [dec(I, 'sicaklik'), gir('sicaklik'), ise('sicaklik > 0 and sicaklik < 100', [yaz('"Sıvı"')], [yaz('"Sıvı değil"')])], [([50], ['Sıvı']), ([100], ['Sıvı değil'])])
TAKDIR = lambda oku: ([dec(I, 'not1, not2'), dec(R, 'ort'), gir('not1'), gir('not2'), ata('ort', '(not1 + not2) / 2')] if oku else [dec(R, 'ort'), gir('ort')]) + [
    ise('ort >= 85', [yaz('"Takdir"')], [ise('ort >= 70', [yaz('"Teşekkür"')], [ise('ort >= 50', [yaz('"Geçtiniz"')], [yaz('"Kaldınız"')])])])]
f('1-4-takdir', 'Takdir, teşekkür, geçti', TAKDIR(True), [([90, 80], ['Takdir']), ([80, 60], ['Teşekkür']), ([60, 50], ['Geçtiniz']), ([40, 30], ['Kaldınız'])])
f('1-4-kendin', 'Pozitif, negatif, sıfır', [dec(I, 'sayi'), gir('sayi'), ise('sayi > 0', [yaz('"Pozitif"')], [ise('sayi < 0', [yaz('"Negatif"')], [yaz('"Sıfır"')])])], [([5], ['Pozitif']), ([-3], ['Negatif']), ([0], ['Sıfır'])])
TEKCIFT = [dec(I, 'sayi'), gir('sayi'), ise('sayi % 2 == 0', [yaz('"Çift"')], [yaz('"Tek"')])]
f('1-4-gorev-1', 'Tek mi, çift mi?', TEKCIFT, [([4], ['Çift']), ([7], ['Tek'])])
f('1-4-gorev-2', 'Oy kullanabilir mi?', [dec(I, 'yas'), gir('yas'), ise('yas >= 18', [yaz('"Oy kullanabilir"')], [yaz('"Oy kullanamaz"')])], [([18], ['Oy kullanabilir']), ([17], ['Oy kullanamaz'])])
f('1-4-gorev-3', 'Takdir–teşekkür izi (ortalama okunur)', TAKDIR(False), [([85], ['Takdir']), ([84], ['Teşekkür']), ([70], ['Teşekkür']), ([49], ['Kaldınız'])])
f('1-4-ornek', 'Hatalı girişi yakalamak', [dec(I, 'not1, not2'), dec(R, 'ort'), gir('not1'), gir('not2'), ata('ort', '(not1 + not2) / 2'),
   ise('ort < 0 or ort > 100', [yaz('"Hatalı giriş!"')], [ise('ort >= 50', [yaz('"Geçtiniz"')], [yaz('"Kaldınız"')])])], [([120, 100], ['Hatalı giriş!']), ([40, 60], ['Geçtiniz']), ([20, 30], ['Kaldınız'])])
f('1-4-foy-1', '100’den büyük mü?', [dec(I, 'sayi'), gir('sayi'), ise('sayi > 100', [yaz('"Büyük"')], [yaz('"Küçük ya da eşit"')])], [([150], ['Büyük']), ([100], ['Küçük ya da eşit'])])
f('1-4-foy-2', 'Eşit mi, farklı mı?', [dec(I, 'sayi1, sayi2'), gir('sayi1'), gir('sayi2'), ise('sayi1 == sayi2', [yaz('"Eşit"')], [yaz('"Farklı"')])], [([5, 5], ['Eşit']), ([5, 6], ['Farklı'])])
f('1-4-foy-3', 'Katı, sıvı, gaz', SICAK, [([-10], ['Katı']), ([0], ['Katı']), ([50], ['Sıvı']), ([100], ['Gaz'])])
f('1-4-foy-5', 'Hatalı giriş ve geçti/kaldı', [dec(I, 'puan'), gir('puan'), ise('puan < 0 or puan > 100', [yaz('"Hatalı giriş"')], [ise('puan >= 50', [yaz('"Geçti"')], [yaz('"Kaldı"')])])], [([120], ['Hatalı giriş']), ([75], ['Geçti']), ([30], ['Kaldı'])])
f('1-4-odev-1', 'Tek mi, çift mi?', TEKCIFT, [([10], ['Çift']), ([15], ['Tek'])])
f('1-4-odev-2', 'Üç sayıdan en büyüğü', [dec(I, 'a, b, c, enb'), gir('a'), gir('b'), gir('c'), ata('enb', 'a'), ise('b > enb', [ata('enb', 'b')]), ise('c > enb', [ata('enb', 'c')]), yaz('"En büyük=" & enb')], [([3, 9, 5], ['En büyük=9']), ([7, 7, 2], ['En büyük=7'])])
f('1-4-odev-3', '500 TL ve üstüne %10 indirim', [dec(R, 'tutar, odenecek'), gir('tutar'), ise('tutar >= 500', [ata('odenecek', 'tutar * 0.9')], [ata('odenecek', 'tutar')]), yaz('odenecek')], [([600], ['540']), ([400], ['400'])])
f('1-4-ek-1', 'Çocuk, genç, yetişkin', [dec(I, 'yas'), gir('yas'), ise('yas <= 12', [yaz('"Çocuk"')], [ise('yas <= 17', [yaz('"Genç"')], [yaz('"Yetişkin"')])])], [([12], ['Çocuk']), ([13], ['Genç']), ([18], ['Yetişkin'])])
f('1-4-ek-2', 'Üçgen olur mu?', [dec(I, 'a, b, c'), gir('a'), gir('b'), gir('c'), ise('a + b > c and a + c > b and b + c > a', [yaz('"Üçgen olur"')], [yaz('"Üçgen olmaz"')])], [([3, 4, 5], ['Üçgen olur']), ([1, 2, 10], ['Üçgen olmaz'])])
f('1-4-ek-3', 'Artık yıl mı?', [dec(I, 'yil'), gir('yil'), ise('(yil % 4 == 0 and yil % 100 != 0) or yil % 400 == 0', [yaz('"Artık yıl"')], [yaz('"Artık yıl değil"')])], [([2024], ['Artık yıl']), ([1900], ['Artık yıl değil']), ([2000], ['Artık yıl'])])

# ───────── 1.5 döngü ─────────
f('1-5-sekil-8', 'Beş kez Merhaba', [dec(I, 'sayac'), ata('sayac', '0'), dongu('sayac < 5', yaz('"Merhaba"'), ata('sayac', 'sayac + 1')), yaz('"Döngüden çıkıldı"')], [([], ['Merhaba'] * 5 + ['Döngüden çıkıldı'])])
f('1-5-sekil-9', '1’den 20’ye', [dec(I, 'sayac'), ata('sayac', '1'), dongu('sayac <= 20', yaz('sayac'), ata('sayac', 'sayac + 1')), yaz('"Döngü bitti"')], [([], [str(i) for i in range(1, 21)] + ['Döngü bitti'])])
f('1-5-sekil-10', 'Döngüyle toplam ve ortalama', [dec(I, 'sayac, toplam, sayi'), dec(R, 'ort'), ata('sayac', '0'), ata('toplam', '0'), dongu('sayac < 3', gir('sayi'), ata('toplam', 'toplam + sayi'), ata('sayac', 'sayac + 1')), ata('ort', 'toplam / 3'), yaz('"Toplam=" & toplam'), yaz('"Ortalama=" & ort')], [([10, 20, 60], ['Toplam=90', 'Ortalama=30'])])
NADET = [dec(I, 'sayac, toplam, adet, puan'), dec(R, 'ort'), ata('sayac', '0'), ata('toplam', '0'), gir('adet'), dongu('sayac < adet', gir('puan'), ata('toplam', 'toplam + puan'), ata('sayac', 'sayac + 1')), ata('ort', 'toplam / adet'), yaz('"Ortalama=" & ort')]
f('1-5-adet', 'Not adedi kadar dönen döngü', NADET, [([3, 60, 70, 80], ['Ortalama=70']), ([2, 45, 50], ['Ortalama=47.5'])])
f('1-5-sayma', 'Kaçı geçti, kaçı kaldı?', [dec(I, 'sayac, puan, gecen, kalan'), ata('sayac', '0'), ata('gecen', '0'), ata('kalan', '0'), dongu('sayac < 5', gir('puan'), ise('puan < 60', [ata('kalan', 'kalan + 1')], [ata('gecen', 'gecen + 1')]), ata('sayac', 'sayac + 1')), yaz('"Geçen=" & gecen'), yaz('"Kalan=" & kalan')], [([50, 70, 80, 30, 90], ['Geçen=3', 'Kalan=2'])])
f('1-5-kendin', '1’den 10’a toplam', [dec(I, 'sayac, toplam'), ata('sayac', '1'), ata('toplam', '0'), dongu('sayac <= 10', ata('toplam', 'toplam + sayac'), ata('sayac', 'sayac + 1')), yaz('toplam')], [([], ['55'])])
f('1-5-gorev-1', '10’dan 1’e geri sayma', [dec(I, 'sayac'), ata('sayac', '10'), dongu('sayac >= 1', yaz('sayac'), ata('sayac', 'sayac - 1'))], [([], [str(i) for i in range(10, 0, -1)])])
f('1-5-gorev-2', '1–20 arasındaki çift sayılar', [dec(I, 'i'), ata('i', '1'), dongu('i <= 20', ise('i % 2 == 0', [yaz('i')]), ata('i', 'i + 1'))], [([], [str(i) for i in range(2, 21, 2)])])
f('1-5-gorev-3', 'Beş nottan en küçüğü', [dec(I, 'sayac, puan, kucuk'), ata('sayac', '0'), ata('kucuk', '100'), dongu('sayac < 5', gir('puan'), ise('puan < kucuk', [ata('kucuk', 'puan')]), ata('sayac', 'sayac + 1')), yaz('"En küçük=" & kucuk')], [([70, 45, 90, 60, 80], ['En küçük=45'])])
f('1-5-ornek', 'Tek sayıların toplamı', [dec(I, 'i, toplam'), ata('i', '1'), ata('toplam', '0'), dongu('i <= 10', ise('i % 2 == 1', [ata('toplam', 'toplam + i')]), ata('i', 'i + 1')), yaz('toplam')], [([], ['25'])])
f('1-5-foy-1', 'Üç kez Python', [dec(I, 'sayac'), ata('sayac', '0'), dongu('sayac < 3', yaz('"Python"'), ata('sayac', 'sayac + 1'))], [([], ['Python'] * 3)])
f('1-5-foy-2', '1’den 5’e', [dec(I, 'sayac'), ata('sayac', '1'), dongu('sayac <= 5', yaz('sayac'), ata('sayac', 'sayac + 1'))], [([], ['1', '2', '3', '4', '5'])])
f('1-5-foy-3', 'Dört sayının toplamı', [dec(I, 'sayac, toplam, sayi'), ata('sayac', '0'), ata('toplam', '0'), dongu('sayac < 4', gir('sayi'), ata('toplam', 'toplam + sayi'), ata('sayac', 'sayac + 1')), yaz('"Toplam=" & toplam')], [([5, 10, 15, 20], ['Toplam=50'])])
f('1-5-foy-5', 'Hatası düzeltilmiş toplam', [dec(I, 'sayac, toplam, sayi'), ata('sayac', '0'), ata('toplam', '0'), dongu('sayac < 5', gir('sayi'), ata('toplam', 'toplam + sayi'), ata('sayac', 'sayac + 1')), yaz('toplam')], [([1, 2, 3, 4, 5], ['15'])], 'toplam = 0 döngüden önce')
f('1-5-odev-1', '5’ten 50’ye beşer beşer', [dec(I, 'sayac'), ata('sayac', '5'), dongu('sayac <= 50', yaz('sayac'), ata('sayac', 'sayac + 5'))], [([], [str(i) for i in range(5, 51, 5)])])
f('1-5-odev-2', 'Söylenen sayıda notun ortalaması', NADET, [([3, 60, 70, 80], ['Ortalama=70'])])
f('1-5-odev-3', 'On sayıdan kaçı 50’den büyük?', [dec(I, 'sayac, sayi, adet'), ata('sayac', '0'), ata('adet', '0'), dongu('sayac < 10', gir('sayi'), ise('sayi > 50', [ata('adet', 'adet + 1')]), ata('sayac', 'sayac + 1')), yaz('"50’den büyük=" & adet')], [([10, 60, 50, 51, 99, 3, 70, 20, 80, 49], ['50’den büyük=5'])])
f('1-5-ek-1', '1–100 arasında 7’nin katları', [dec(I, 'i'), ata('i', '7'), dongu('i <= 100', yaz('i'), ata('i', 'i + 7'))], [([], [str(i) for i in range(7, 101, 7)])])
f('1-5-ek-2', '0 girilene kadar toplam', [dec(I, 'sayi, toplam'), ata('toplam', '0'), gir('sayi'), dongu('sayi != 0', ata('toplam', 'toplam + sayi'), gir('sayi')), yaz('"Toplam=" & toplam')], [([5, 8, 0], ['Toplam=13']), ([0], ['Toplam=0'])])
f('1-5-ek-3', 'Beş sayının en büyüğü', [dec(I, 'sayac, sayi, enb'), gir('enb'), ata('sayac', '1'), dongu('sayac < 5', gir('sayi'), ise('sayi > enb', [ata('enb', 'sayi')]), ata('sayac', 'sayac + 1')), yaz('"En büyük=" & enb')], [([4, 9, 2, 9, 7], ['En büyük=9'])])

# ───────── kitaba girecek parçalar ─────────
TANITIM = p('Kitaptaki her akış şemasının yanında aynı programın <b>Flowgorithm</b> hâli var. Flowgorithm şemayı İngilizce anahtar sözcüklerle gösterir ve iki kuralı daha vardır: değişkenler kullanılmadan önce <b>tanımlanır</b> (Declare) ve döngü <b>altıgenle</b> çizilir.') + tw(
    ['Flowgorithm’de', 'Kitapta', 'Anlamı'],
    [['Main / End', 'Başla / Bitir', 'Programın başı ve sonu'], ['Declare: <code>Integer a</code>, <code>Real ort</code>', '—', 'Değişkeni türüyle tanımla: Integer tam sayı, Real ondalıklı sayı'],
     ['Input <code>a</code>', '<code>a oku</code>', 'Kullanıcıdan değer al'], ['Output <code>kare</code>', '<code>kare yaz</code>', 'Ekrana yaz; <code>&amp;</code> yazıları birleştirir: <code>"Ortalama=" &amp; ortalama</code>'],
     ['Assign: <code>kare = a * a</code>', 'İşlem kutusu', 'Hesapla ve değişkene koy'], ['Eşkenar dörtgen, True / False', 'Karar, Evet / Hayır', 'True sağdaki, False soldaki yol'],
     ['Altıgen (While)', 'Geri dönen oklu karar', 'Koşul True oldukça gövde tekrar çalışır']]) + p('Her Flowgorithm şemasının altında örnek girdilerle çalıştırma sonucu yazar. Şemaları Flowgorithm’de kendin çizip aynı girdilerle çalıştır ve sonucu karşılaştır.')

def gorev_coz(*anahtarlar, ek=''):
    return coz('Görevin Flowgorithm çözümleri', *[F[k] for k in anahtarlar], ek)

ODEV_KART = {'id': 'ek-flowgorithm', 'title': 'Öğretmen için: Seviye 1 ödevlerinin Flowgorithm çözümleri', 'html': ogretmene(
    p('Ders 1.3, 1.4 ve 1.5’in ödevlerinin (derste verilen üç ödev ve üç ek ödev) Flowgorithm çözümleri. Her çözüm derlemede örnek girdilerle çalıştırılarak denetlendi. Flowgorithm dosyaları (.fprg) kitabın deposundaki <code>flowgorithm/</code> klasöründedir; dosya adı aşağıdaki başlıktaki kimlikle aynıdır.') +
    h3('Ders 1.3 · Akış Şeması') + ''.join(F[k] for k in ['1-3-odev-1', '1-3-odev-2', '1-3-odev-3', '1-3-ek-1', '1-3-ek-2']) +
    p('1.3’ün üçüncü ek ödevi (bilerek hatalı şema) öğrencinin kendi çizimine bağlı olduğu için çözümü yoktur.') +
    h3('Ders 1.4 · Karar') + ''.join(F[k] for k in ['1-4-odev-1', '1-4-odev-2', '1-4-odev-3', '1-4-ek-1', '1-4-ek-2', '1-4-ek-3']) +
    h3('Ders 1.5 · Döngü') + ''.join(F[k] for k in ['1-5-odev-1', '1-5-odev-2', '1-5-odev-3', '1-5-ek-1', '1-5-ek-2', '1-5-ek-3']), 'Ödev çözümleri')}
