# -*- coding: utf-8 -*-
"""Flowgorithm alıştırma seti: konu konu 42 örnek (sıralı, karar, döngü, dizi, fonksiyon ve metin).
Kitabın 1.3–1.5 derslerinde zaten çözülmüş olanlar (iki sayının ortalaması, dikdörtgen, °C→°F, tek/çift, pozitif/negatif/sıfır,
üç sayının en büyüğü, artık yıl, suyun hâli) buraya alınmadı. Her çözüm derlemede örnek girdilerle çalıştırılıp doğrulanır."""
import random
from fg import fg, coz
from kit import p, h3, ogretmene
I, R, S, B = 'Integer', 'Real', 'String', 'Boolean'
def dec(t, ad): return ('dec', t, ad)
def dizi(t, ad, n): return ('arr', t, ad, n)
def gir(v): return ('in', v)
def yaz(e): return ('out', e)
def yan(e): return ('out', e, False)          # Newline kapalı: aynı satıra yazar
def ata(v, e): return ('set', v, e)
def ise(k, a, b=()): return ('if', k, list(a), list(b))
def dongu(k, *g): return ('while', k, list(g))
def icin(v, bas, bit, *g, adim=1): return ('for', v, bas, bit, adim, list(g))

SORU, F = [], {}
def f(no, baslik, soru, nodes, testler, not_='', fonks=()):
    k = 'ek-fg-%02d' % no
    F[k] = fg(k, baslik, nodes, testler, not_, fonks, seviye='Alıştırma seti')
    SORU.append((no, baslik, soru, k))

# ───────── 1) sıralı yapı ─────────
f(1, 'Dairenin alanı ve çevresi', 'Yarıçapı (r) girilen dairenin alanını ve çevresini yazdırın. Flowgorithm’in hazır <code>Pi</code> sabitini kullanın.',
  [dec(R, 'r, alan, cevre'), gir('r'), ata('alan', 'Pi * r ^ 2'), ata('cevre', '2 * Pi * r'), yaz('"Alan=" & alan'), yaz('"Çevre=" & cevre')],
  [([1], ['Alan=3.141592654', 'Çevre=6.283185307']), ([10], ['Alan=314.1592654', 'Çevre=62.83185307'])],
  'Flowgorithm ondalıkları daha uzun yazabilir.')
f(2, 'KDV dahil fiyat', 'Ürünün vergisiz fiyatını ve KDV oranını (%) alın; KDV tutarını ve KDV dahil fiyatı yazdırın.',
  [dec(R, 'fiyat, oran, kdv, toplam'), gir('fiyat'), gir('oran'), ata('kdv', 'fiyat * (oran / 100)'), ata('toplam', 'fiyat + kdv'), yaz('"KDV=" & kdv'), yaz('"Toplam=" & toplam')],
  [([100, 20], ['KDV=20', 'Toplam=120']), ([250, 10], ['KDV=25', 'Toplam=275'])])
f(3, 'İki değişkeni yer değiştirme (swap)', 'A ve B’yi okuyun, üçüncü bir <b>gecici</b> değişkenle değerlerini değiştirin; önce ve sonra yazdırın.',
  [dec(I, 'a, b, gecici'), gir('a'), gir('b'), yaz('"Önce: A=" & a & " B=" & b'), ata('gecici', 'a'), ata('a', 'b'), ata('b', 'gecici'), yaz('"Sonra: A=" & a & " B=" & b')],
  [([3, 8], ['Önce: A=3 B=8', 'Sonra: A=8 B=3'])])
f(4, 'Hipotenüs', 'İki dik kenarı girilen dik üçgenin hipotenüsünü Pisagor bağıntısıyla bulun. Karekök için <code>Sqrt()</code> kullanın.',
  [dec(R, 'a, b, c'), gir('a'), gir('b'), ata('c', 'Sqrt(a ^ 2 + b ^ 2)'), yaz('"Hipotenüs=" & c')],
  [([3, 4], ['Hipotenüs=5']), ([6, 8], ['Hipotenüs=10'])])
f(5, 'Hız, yol, zaman', 'Gidilecek yolu (km) ve ortalama hızı (km/sa) alın; yolculuğun kaç saat süreceğini yazdırın.',
  [dec(R, 'yol, hiz, zaman'), gir('yol'), gir('hiz'), ata('zaman', 'yol / hiz'), yaz('"Süre=" & zaman & " saat"')],
  [([300, 120], ['Süre=2.5 saat']), ([90, 60], ['Süre=1.5 saat'])])
f(6, 'Üç basamaklı sayının rakamları toplamı', 'Üç basamaklı bir sayının yüzler, onlar ve birler basamağını ayırıp toplayın. <code>%</code> (kalan) ve <code>Int()</code> (tam kısım) kullanın.',
  [dec(I, 'sayi, yuzler, onlar, birler, toplam'), gir('sayi'), ata('yuzler', 'Int(sayi / 100)'), ata('onlar', 'Int(sayi / 10) % 10'), ata('birler', 'sayi % 10'),
   ata('toplam', 'yuzler + onlar + birler'), yaz('"Toplam=" & toplam')],
  [([472], ['Toplam=13']), ([905], ['Toplam=14'])])
f(7, 'Saniyeyi saat, dakika, saniyeye çevirme', 'Girilen toplam saniyenin kaç saat, kaç dakika, kaç saniye ettiğini yazdırın.',
  [dec(I, 'toplam, saat, dakika, saniye, kalan'), gir('toplam'), ata('saat', 'Int(toplam / 3600)'), ata('kalan', 'toplam % 3600'), ata('dakika', 'Int(kalan / 60)'), ata('saniye', 'kalan % 60'),
   yaz('saat & " saat " & dakika & " dakika " & saniye & " saniye"')],
  [([3725], ['1 saat 2 dakika 5 saniye']), ([59], ['0 saat 0 dakika 59 saniye'])])

# ───────── 2) karar ─────────
f(8, 'Vize %40, final %60', 'Vize notunun %40’ı ile final notunun %60’ını toplayın. Ortalama 50 ve üstüyse <b>ve</b> final en az 50 ise “Geçti”, değilse “Kaldı” yazdırın.',
  [dec(I, 'vize, final'), dec(R, 'ort'), gir('vize'), gir('final'), ata('ort', 'vize * 0.4 + final * 0.6'), yaz('"Ortalama=" & ort'),
   ise('ort >= 50 and final >= 50', [yaz('"Geçti"')], [yaz('"Kaldı"')])],
  [([40, 60], ['Ortalama=52', 'Geçti']), ([90, 40], ['Ortalama=60', 'Kaldı']), ([30, 50], ['Ortalama=42', 'Kaldı'])])
f(9, 'Vücut kitle indeksi', 'Boy (metre) ve kilodan VKİ’yi hesaplayın (<code>kilo / (boy * boy)</code>); Zayıf (&lt;18.5), Normal (&lt;25), Fazla kilolu (&lt;30), Obez (≥30) yazdırın.',
  [dec(R, 'boy, kilo, vki'), gir('boy'), gir('kilo'), ata('vki', 'kilo / (boy * boy)'),
   ise('vki < 18.5', [yaz('"Zayıf"')], [ise('vki < 25', [yaz('"Normal"')], [ise('vki < 30', [yaz('"Fazla kilolu"')], [yaz('"Obez"')])])])],
  [([1.8, 55], ['Zayıf']), ([1.7, 65], ['Normal']), ([1.6, 70], ['Fazla kilolu']), ([1.6, 90], ['Obez'])])
f(10, 'Dört işlem hesap makinesi', 'İki sayı ve bir işlem işareti (+, -, *, /) alın; sonucu yazdırın. Sıfıra bölmeyi engelleyin. İşareti <b>String</b> değişkende tutun.',
  [dec(R, 'a, b'), dec(S, 'islem'), gir('a'), gir('islem'), gir('b'),
   ise('islem == "+"', [yaz('a + b')], [ise('islem == "-"', [yaz('a - b')], [ise('islem == "*"', [yaz('a * b')],
       [ise('islem == "/"', [ise('b == 0', [yaz('"Sıfıra bölünemez"')], [yaz('a / b')])], [yaz('"Geçersiz işlem"')])])])])],
  [([8, '+', 2], ['10']), ([8, '-', 2], ['6']), ([8, '*', 2], ['16']), ([8, '/', 2], ['4']), ([8, '/', 0], ['Sıfıra bölünemez']), ([8, '%', 2], ['Geçersiz işlem'])])
f(11, 'Üçgen çeşidi', 'Üç kenarı girilen üçgenin eşkenar, ikizkenar ya da çeşitkenar olduğunu yazdırın. Önce üç kenarın eşitliğine bakın.',
  [dec(I, 'a, b, c'), gir('a'), gir('b'), gir('c'),
   ise('a == b and b == c', [yaz('"Eşkenar"')], [ise('a == b or b == c or a == c', [yaz('"İkizkenar"')], [yaz('"Çeşitkenar"')])])],
  [([5, 5, 5], ['Eşkenar']), ([5, 5, 8], ['İkizkenar']), ([3, 4, 5], ['Çeşitkenar'])])
f(12, 'Kargo ücreti', 'Alışveriş 500 TL ve üstüyse kargo ücretsiz, altındaysa 45 TL kargo eklenerek ödenecek tutarı yazdırın.',
  [dec(R, 'tutar, odenecek'), gir('tutar'), ise('tutar >= 500', [ata('odenecek', 'tutar'), yaz('"Kargo ücretsiz"')], [ata('odenecek', 'tutar + 45')]), yaz('"Ödenecek=" & odenecek')],
  [([600], ['Kargo ücretsiz', 'Ödenecek=600']), ([300], ['Ödenecek=345'])])

# ───────── 3) döngü ─────────
f(13, '1’den N’ye toplam (For)', 'Girilen N’ye kadar olan sayıların toplamını <b>For</b> döngüsüyle bulun.',
  [dec(I, 'n, i, toplam'), gir('n'), ata('toplam', '0'), icin('i', '1', 'n', ata('toplam', 'toplam + i')), yaz('"Toplam=" & toplam')],
  [([10], ['Toplam=55']), ([100], ['Toplam=5050'])])
f(14, 'Faktöriyel', 'Girilen sayının faktöriyelini (N!) bulun. Çarpımın etkisiz elemanı 1 olduğu için sonuc = 1 ile başlayın.',
  [dec(I, 'n, i, sonuc'), gir('n'), ata('sonuc', '1'), icin('i', '1', 'n', ata('sonuc', 'sonuc * i')), yaz('n & "! = " & sonuc')],
  [([5], ['5! = 120']), ([0], ['0! = 1'])])
f(15, 'Çarpım tablosu', 'Girilen sayının 1’den 10’a kadar çarpım tablosunu alt alta yazdırın.',
  [dec(I, 'sayi, i'), gir('sayi'), icin('i', '1', '10', yaz('sayi & " x " & i & " = " & (sayi * i)'))],
  [([7], ['7 x %d = %d' % (i, 7 * i) for i in range(1, 11)])])
f(16, 'Aralıktaki tek ve çiftlerin toplamı', 'Başlangıç ve bitiş değeri girilen aralıktaki tek sayıların ve çift sayıların toplamını ayrı ayrı bulun.',
  [dec(I, 'bas, bit, i, tek, cift'), gir('bas'), gir('bit'), ata('tek', '0'), ata('cift', '0'),
   icin('i', 'bas', 'bit', ise('i % 2 == 0', [ata('cift', 'cift + i')], [ata('tek', 'tek + i')])), yaz('"Tek=" & tek'), yaz('"Çift=" & cift')],
  [([1, 10], ['Tek=25', 'Çift=30']), ([4, 7], ['Tek=12', 'Çift=10'])])
f(17, 'Döngüyle üs alma', 'Taban ve üssü alın; <code>^</code> kullanmadan, sonucu üs kadar tabanla çarparak hesaplayın.',
  [dec(I, 'taban, us, i, sonuc'), gir('taban'), gir('us'), ata('sonuc', '1'), icin('i', '1', 'us', ata('sonuc', 'sonuc * taban')), yaz('"Sonuç=" & sonuc')],
  [([2, 10], ['Sonuç=1024']), ([5, 0], ['Sonuç=1'])])
f(18, 'Asal mı?', 'Girilen sayının asal olup olmadığını bulun: 2’den sayi − 1’e kadar bölenleri sayın; bölen yoksa (ve sayı 1’den büyükse) asaldır.',
  [dec(I, 'sayi, i, bolen'), gir('sayi'), ata('bolen', '0'), icin('i', '2', 'sayi - 1', ise('sayi % i == 0', [ata('bolen', 'bolen + 1')])),
   ise('sayi > 1 and bolen == 0', [yaz('"Asal"')], [yaz('"Asal değil"')])],
  [([13], ['Asal']), ([12], ['Asal değil']), ([1], ['Asal değil']), ([2], ['Asal'])])
f(19, 'Fibonacci: ilk N terim', 'İstenen sayıda Fibonacci terimini (0, 1, 1, 2, 3, 5, 8 …) yazdırın. a = 0, b = 1 ile başlayıp her adımda kaydırın.',
  [dec(I, 'n, i, a, b, c'), gir('n'), ata('a', '0'), ata('b', '1'), icin('i', '1', 'n', yaz('a'), ata('c', 'a + b'), ata('a', 'b'), ata('b', 'c'))],
  [([8], ['0', '1', '1', '2', '3', '5', '8', '13'])])
f(20, 'Mükemmel sayı', 'Kendisi hariç bölenlerinin toplamı kendisine eşit olan sayı mükemmeldir (6 = 1 + 2 + 3). Girilen sayıyı kontrol edin.',
  [dec(I, 'sayi, i, toplam'), gir('sayi'), ata('toplam', '0'), icin('i', '1', 'Int(sayi / 2)', ise('sayi % i == 0', [ata('toplam', 'toplam + i')])),
   ise('toplam == sayi', [yaz('"Mükemmel sayı"')], [yaz('"Mükemmel değil"')])],
  [([6], ['Mükemmel sayı']), ([28], ['Mükemmel sayı']), ([12], ['Mükemmel değil'])])
f(21, '0 girilene kadar toplam ve adet', '0 girilene kadar sayı isteyin; sonunda girilen sayıların toplamını ve adedini yazdırın.',
  [dec(I, 'sayi, toplam, adet'), ata('toplam', '0'), ata('adet', '0'), gir('sayi'), dongu('sayi != 0', ata('toplam', 'toplam + sayi'), ata('adet', 'adet + 1'), gir('sayi')),
   yaz('"Toplam=" & toplam'), yaz('"Adet=" & adet')],
  [([5, 8, 7, 0], ['Toplam=20', 'Adet=3']), ([0], ['Toplam=0', 'Adet=0'])])
f(22, 'Basamak sayısı', 'Girilen pozitif sayının kaç basamaklı olduğunu While döngüsüyle bulun: sayı 0’dan büyük oldukça 10’a bölün, sayacı artırın.',
  [dec(I, 'sayi, basamak'), gir('sayi'), ata('basamak', '0'), dongu('sayi > 0', ata('sayi', 'Int(sayi / 10)'), ata('basamak', 'basamak + 1')), yaz('"Basamak=" & basamak')],
  [([2026], ['Basamak=4']), ([7], ['Basamak=1'])])
f(23, 'Sayıyı ters çevirme', 'Girilen sayının basamaklarını ters çevirip yeni sayıyı yazdırın (1234 → 4321).',
  [dec(I, 'sayi, ters'), gir('sayi'), ata('ters', '0'), dongu('sayi > 0', ata('ters', 'ters * 10 + sayi % 10'), ata('sayi', 'Int(sayi / 10)')), yaz('ters')],
  [([1234], ['4321']), ([907], ['709'])])
f(24, 'Sayı tahmin oyunu', 'Bilgisayar 1–100 arasında sayı tutsun (<code>Random(100) + 1</code>). Kullanıcıya “Daha büyük / Daha küçük” diye yol gösterin; bulunca deneme sayısını yazdırın.',
  [dec(I, 'hedef, tahmin, deneme'), ata('hedef', 'Random(100) + 1'), ata('deneme', '0'), ata('tahmin', '0'),
   dongu('tahmin != hedef', gir('tahmin'), ata('deneme', 'deneme + 1'),
         ise('tahmin < hedef', [yaz('"Daha büyük"')], [ise('tahmin > hedef', [yaz('"Daha küçük"')])])),
   yaz('"Bildin! Deneme=" & deneme')],
  [([50, 25, 37, 42], ['Daha küçük', 'Daha büyük', 'Daha büyük', 'Bildin! Deneme=4'], [41])],
  'örnekte bilgisayarın tuttuğu sayı 42')
f(25, 'EBOB', 'İki pozitif sayının en büyük ortak bölenini bulun: 1’den küçük sayıya kadar ikisini de tam bölen son sayıyı saklayın.',
  [dec(I, 'a, b, kucuk, i, ebob'), gir('a'), gir('b'), ise('a < b', [ata('kucuk', 'a')], [ata('kucuk', 'b')]), ata('ebob', '1'),
   icin('i', '1', 'kucuk', ise('a % i == 0 and b % i == 0', [ata('ebob', 'i')])), yaz('"EBOB=" & ebob')],
  [([12, 18], ['EBOB=6']), ([17, 5], ['EBOB=1'])])
f(26, 'Üç haklı şifre', 'Sabit şifreyi (1234) girmek için en çok 3 hak verin. Doğruysa “Giriş başarılı”, üç kez yanlışsa “Hesap bloke” yazdırın.',
  [dec(S, 'sifre, girilen'), dec(I, 'hak'), ata('sifre', '"1234"'), ata('girilen', '""'), ata('hak', '3'),
   dongu('hak > 0 and girilen != sifre', gir('girilen'), ata('hak', 'hak - 1')),
   ise('girilen == sifre', [yaz('"Giriş başarılı"')], [yaz('"Hesap bloke"')])],
  [(['1111', '1234'], ['Giriş başarılı']), (['1', '2', '3'], ['Hesap bloke'])])
f(27, 'Yıldızlarla dik üçgen', 'Girilen satır sayısı kadar yıldızdan dik üçgen çizin. İç içe iki For; içteki Output’ta <b>Newline</b> kapalı.',
  [dec(I, 'n, i, j'), gir('n'), icin('i', '1', 'n', icin('j', '1', 'i', yan('"*"')), yaz('""'))],
  [([4], ['*', '**', '***', '****'])],
  'içteki Output kutusunda Newline işareti kaldırılır')

# ───────── 4) dizi ─────────
D10 = [12, 7, 30, 18, 5, 22, 9, 15, 27, 3]
f(28, 'Dizinin ortalaması ve ortalamayı geçenler', '10 elemanlı diziye sayı okuyun; ortalamayı ve ortalamanın üstündeki elemanları yazdırın. İki döngü gerekir.',
  [dizi(I, 'dizi', 10), dec(I, 'i, toplam'), dec(R, 'ort'), ata('toplam', '0'),
   icin('i', '0', '9', gir('dizi[i]'), ata('toplam', 'toplam + dizi[i]')), ata('ort', 'toplam / 10'), yaz('"Ortalama=" & ort'),
   icin('i', '0', '9', ise('dizi[i] > ort', [yaz('dizi[i]')]))],
  [(D10, ['Ortalama=14.8', '30', '18', '22', '15', '27'])])
random.seed(37); R15 = [random.randrange(100) for _ in range(15)]
f(29, 'Rastgele dizide en büyük ve en küçük', '15 elemanlı diziyi <code>Random(100)</code> ile doldurun; en büyük ve en küçük elemanı bulun (başlangıçta ikisi de dizi[0]).',
  [dizi(I, 'dizi', 15), dec(I, 'i, enb, enk'), icin('i', '0', '14', ata('dizi[i]', 'Random(100)'), yan('dizi[i] & " "')), yaz('""'),
   ata('enb', 'dizi[0]'), ata('enk', 'dizi[0]'),
   icin('i', '1', '14', ise('dizi[i] > enb', [ata('enb', 'dizi[i]')]), ise('dizi[i] < enk', [ata('enk', 'dizi[i]')])),
   yaz('"En büyük=" & enb'), yaz('"En küçük=" & enk')],
  [([], [''.join('%d ' % x for x in R15), 'En büyük=%d' % max(R15), 'En küçük=%d' % min(R15)], R15)],
  'sayılar rastgele; her çalıştırmada değişir')
f(30, 'Diziyi tersten yazdırma', '8 elemanlı diziyi okuyun; son elemandan ilke doğru yazdırın. For döngüsü 7’den 0’a <b>azalan</b> (Decreasing) çalışır.',
  [dizi(I, 'dizi', 8), dec(I, 'i'), icin('i', '0', '7', gir('dizi[i]')), icin('i', '7', '0', yaz('dizi[i]'), adim=-1)],
  [([1, 2, 3, 4, 5, 6, 7, 8], ['8', '7', '6', '5', '4', '3', '2', '1'])])
f(31, 'Doğrusal arama', '10 elemanlı dizide aranan sayı var mı? Varsa indeksini yazdırın. <b>Boolean</b> bir <code>bulundu</code> bayrağı kullanın.',
  [dizi(I, 'dizi', 10), dec(I, 'i, aranan'), dec(B, 'bulundu'), icin('i', '0', '9', gir('dizi[i]')), gir('aranan'), ata('bulundu', 'false'),
   icin('i', '0', '9', ise('dizi[i] == aranan', [yaz('"Bulundu, indeks=" & i'), ata('bulundu', 'true')])),
   ise('not bulundu', [yaz('"Bulunamadı"')])],
  [(D10 + [22], ['Bulundu, indeks=5']), (D10 + [4], ['Bulunamadı'])])
D20 = [4, -2, 0, 7, -9, 3, 0, 5, -1, 8, 6, 0, -3, 2, 1, -7, 9, 0, 4, -5]
f(32, 'Pozitif, negatif, sıfır sayısı', '20 elemanlı dizide kaç pozitif, kaç negatif, kaç sıfır olduğunu üç ayrı sayaçla bulun.',
  [dizi(I, 'dizi', 20), dec(I, 'i, poz, neg, sifir'), ata('poz', '0'), ata('neg', '0'), ata('sifir', '0'),
   icin('i', '0', '19', gir('dizi[i]'), ise('dizi[i] > 0', [ata('poz', 'poz + 1')], [ise('dizi[i] < 0', [ata('neg', 'neg + 1')], [ata('sifir', 'sifir + 1')])])),
   yaz('"Pozitif=" & poz'), yaz('"Negatif=" & neg'), yaz('"Sıfır=" & sifir')],
  [(D20, ['Pozitif=%d' % sum(x > 0 for x in D20), 'Negatif=%d' % sum(x < 0 for x in D20), 'Sıfır=%d' % D20.count(0)])])
f(33, 'Kabarcık sıralaması (bubble sort)', '6 elemanlı diziyi küçükten büyüğe sıralayın: iç içe iki döngüde komşuları karşılaştırıp (<code>dizi[j] &gt; dizi[j + 1]</code>) yer değiştirin.',
  [dizi(I, 'dizi', 6), dec(I, 'i, j, gecici'), icin('i', '0', '5', gir('dizi[i]')),
   icin('i', '0', '4', icin('j', '0', '4 - i', ise('dizi[j] > dizi[j + 1]', [ata('gecici', 'dizi[j]'), ata('dizi[j]', 'dizi[j + 1]'), ata('dizi[j + 1]', 'gecici')]))),
   icin('i', '0', '5', yan('dizi[i] & " "'))],
  [([9, 4, 7, 1, 8, 2], ['1 2 4 7 8 9 ']), ([3, 3, 1, 2, 6, 5], ['1 2 3 3 5 6 '])])
f(34, 'İki diziyi toplama', '5’er elemanlı A ve B dizilerini okuyun; aynı indekstekileri toplayıp C dizisine koyun ve C’yi yazdırın.',
  [dizi(I, 'a', 5), dizi(I, 'b', 5), dizi(I, 'c', 5), dec(I, 'i'), icin('i', '0', '4', gir('a[i]')), icin('i', '0', '4', gir('b[i]')),
   icin('i', '0', '4', ata('c[i]', 'a[i] + b[i]'), yaz('c[i]'))],
  [([1, 2, 3, 4, 5, 10, 20, 30, 40, 50], ['11', '22', '33', '44', '55'])])
f(35, 'Aranan sayı kaç kez geçiyor?', '10 elemanlı dizide aranan sayının kaç kez geçtiğini bulun.',
  [dizi(I, 'dizi', 10), dec(I, 'i, aranan, sayac'), icin('i', '0', '9', gir('dizi[i]')), gir('aranan'), ata('sayac', '0'),
   icin('i', '0', '9', ise('dizi[i] == aranan', [ata('sayac', 'sayac + 1')])), yaz('aranan & " sayısı " & sayac & " kez geçiyor"')],
  [([3, 5, 3, 1, 3, 8, 2, 3, 9, 5, 3], ['3 sayısı 4 kez geçiyor']), ([3, 5, 3, 1, 3, 8, 2, 3, 9, 5, 7], ['7 sayısı 0 kez geçiyor'])])
random.seed(44); ZAR = [random.randrange(6) for _ in range(600)]
f(36, 'Zar atma: frekans dizisi', '600 kez zar atın (<code>Random(6)</code> 0–5 verir); her yüzün kaç kez geldiğini 6 elemanlı dizide sayın.',
  [dizi(I, 'frekans', 6), dec(I, 'i, zar'), icin('i', '0', '5', ata('frekans[i]', '0')),
   icin('i', '1', '600', ata('zar', 'Random(6)'), ata('frekans[zar]', 'frekans[zar] + 1')),
   icin('i', '0', '5', yaz('(i + 1) & ". yüz: " & frekans[i]'))],
  [([], ['%d. yüz: %d' % (i + 1, ZAR.count(i)) for i in range(6)], ZAR)],
  'atışlar rastgele; her çalıştırmada sayılar değişir ama toplamları hep 600')

# ───────── 5) fonksiyon ve metin ─────────
FAKT = ('Faktoriyel', I, 'sonuc', [(I, 'n')], [dec(I, 'i, sonuc'), ata('sonuc', '1'), icin('i', '1', 'n', ata('sonuc', 'sonuc * i'))])
f(37, 'Faktöriyel fonksiyonu', 'Parametre olarak tam sayı alan ve faktöriyelini döndüren (Return) bir <b>Faktoriyel</b> fonksiyonu yazın; Main’den çağırın.',
  [dec(I, 'sayi'), gir('sayi'), yaz('sayi & "! = " & Faktoriyel(sayi)')],
  [([5], ['5! = 120']), ([6], ['6! = 720'])], 'fonksiyonun dönüş türü Integer', [FAKT])
ASAL = ('AsalMi', B, 'asal', [(I, 'n')], [dec(B, 'asal'), dec(I, 'i'), ata('asal', 'n > 1'), icin('i', '2', 'n - 1', ise('n % i == 0', [ata('asal', 'false')]))])
PR = [n for n in range(2, 101) if all(n % d for d in range(2, n))]
f(38, 'AsalMi fonksiyonu: 1–100 asalları', 'Sayı asalsa True, değilse False döndüren <b>AsalMi</b> fonksiyonu yazın; Main’de For ile 1–100 arasındaki asalları listeleyin.',
  [dec(I, 'i'), icin('i', '1', '100', ise('AsalMi(i)', [yan('i & " "')]))],
  [([], [''.join('%d ' % x for x in PR)])], 'fonksiyonun dönüş türü Boolean', [ASAL])
f(39, 'Metni tersten yazdırma', 'Girilen metni harf harf tersten yazdırın: <code>Len(metin)</code> uzunluğu, <code>Char(metin, i)</code> i. harfi verir (ilk harf 0).',
  [dec(S, 'metin'), dec(I, 'i'), gir('metin'), icin('i', 'Len(metin) - 1', '0', yan('Char(metin, i)'), adim=-1)],
  [(['Python'], ['nohtyP']), (['kitap'], ['patik'])])
f(40, 'Palindrom mu?', 'Girilen kelimenin tersi kendisine eşit mi (kazak, neden)? Tersini yeni bir String’de kurup karşılaştırın.',
  [dec(S, 'kelime, ters'), dec(I, 'i'), gir('kelime'), ata('ters', '""'), icin('i', 'Len(kelime) - 1', '0', ata('ters', 'ters & Char(kelime, i)'), adim=-1),
   ise('ters == kelime', [yaz('"Palindrom"')], [yaz('"Palindrom değil"')])],
  [(['kazak'], ['Palindrom']), (['neden'], ['Palindrom']), (['kitap'], ['Palindrom değil'])])
f(41, 'Sesli harf sayısı', 'Girilen cümlede kaç sesli harf (a, e, ı, i, o, ö, u, ü) olduğunu bulun. Her harfi <code>Char()</code> ile çekip sesliler metnindeki harflerle karşılaştırın.',
  [dec(S, 'cumle, sesli'), dec(I, 'i, j, adet'), gir('cumle'), ata('sesli', '"aeıioöuü"'), ata('adet', '0'),
   icin('i', '0', 'Len(cumle) - 1', icin('j', '0', '7', ise('Char(cumle, i) == Char(sesli, j)', [ata('adet', 'adet + 1')]))),
   yaz('"Sesli harf=" & adet')],
  [(['bilgisayar öğretmeni'], ['Sesli harf=8']), (['merhaba dünya'], ['Sesli harf=5'])], 'cümleyi küçük harfle girin')
f(42, 'ATM menüsü', '1-Bakiye, 2-Para yatır, 3-Para çek, 4-Çıkış menüsüyle sürekli çalışan bir ATM yazın. Bakiye 1000 TL ile başlasın; yetersiz bakiyede para çekilmesin.',
  [dec(I, 'secim'), dec(R, 'bakiye, miktar'), ata('bakiye', '1000'), ata('secim', '0'),
   dongu('secim != 4', yaz('"1-Bakiye 2-Yatır 3-Çek 4-Çıkış"'), gir('secim'),
         ise('secim == 1', [yaz('"Bakiye=" & bakiye')]),
         ise('secim == 2', [gir('miktar'), ata('bakiye', 'bakiye + miktar')]),
         ise('secim == 3', [gir('miktar'), ise('miktar > bakiye', [yaz('"Yetersiz bakiye"')], [ata('bakiye', 'bakiye - miktar')])])),
   yaz('"İyi günler"')],
  [([2, 500, 3, 2000, 3, 300, 1, 4], ['1-Bakiye 2-Yatır 3-Çek 4-Çıkış'] * 2 + ['Yetersiz bakiye'] + ['1-Bakiye 2-Yatır 3-Çek 4-Çıkış'] * 2 + ['Bakiye=1200', '1-Bakiye 2-Yatır 3-Çek 4-Çıkış', 'İyi günler'])],
  'her menü işi ayrı bir fonksiyona da alınabilir')

# ───────── kitaba girecek kart ─────────
GRUP = [(1, 'Sıralı yapı: Declare, Input, Assign, Output'), (8, 'Karar: If'), (13, 'Döngü: For ve While'), (28, 'Dizi (Array)'), (37, 'Fonksiyon ve metin')]
def _kart():
    s = p('Konu konu <b>42 Flowgorithm alıştırması</b>. Önce soruyu kendin çöz, sonra <b>Cevap</b>’ı açıp Flowgorithm şemasıyla karşılaştır. '
          'Her cevap derlemede örnek girdilerle çalıştırılarak denetlendi; <code>.fprg</code> dosyaları kitabın deposundaki <code>flowgorithm/</code> klasöründe (<code>ek-fg-01.fprg</code> …). '
          'Şemalar Flowgorithm’in şekil ve renk düzenine göre çizildi; Flowgorithm’den alınmış ekran görüntüsü değildir.',
          'İki sayının ortalaması, dikdörtgenin alanı ve çevresi, santigrattan fahrenhayta, tek/çift, pozitif/negatif/sıfır, üç sayının en büyüğü, artık yıl ve suyun hâli '
          'kitabın 1.3, 1.4 ve 1.5 derslerinde çözüldüğü için burada tekrarlanmadı.',
          'Yeni Flowgorithm araçları: <b>For</b> döngüsü (<code>i = 1 to n</code>, azalan için <code>down to</code>), <b>dizi</b> (Declare’de Array), '
          '<b>fonksiyon</b> (Add Function, Return), hazır fonksiyonlar <code>Sqrt</code>, <code>Int</code>, <code>Len</code>, <code>Char</code>, <code>Random</code> ve <code>Pi</code> sabiti; '
          '<code>^</code> üs alır, Output’ta <b>Newline</b> kapatılırsa sonraki çıktı aynı satıra yazılır.')
    gi = 0
    for no, baslik, soru, k in SORU:
        if gi < len(GRUP) and no == GRUP[gi][0]: s += h3(GRUP[gi][1]); gi += 1
        s += p('<b>%d. %s.</b> %s' % (no, baslik, soru)) + ogretmene(coz('Cevap: Flowgorithm şeması', F[k]), 'Cevap')
    return s
KART = {'id': 'ek-fg-set', 'title': 'Flowgorithm alıştırma seti: 42 örnek ve cevapları', 'html': _kart()}
