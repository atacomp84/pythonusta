# -*- coding: utf-8 -*-
"""Derslere eklenen “Daha fazla örnek” kutuları. Konu listesi yaygın Python alıştırmalarından (1kodum.com “Python Örnekleri”
sayfasıyla karşılaştırılıp kitapta olmayanlar) seçildi; kod, sayılar ve açıklamalar kitabın kendi yazımıdır, kopyalanmadı.
Her kod derlemede çalıştırılır (kit.py). build.py kutuyu dersin “Sonraki derse köprü” kutusundan hemen önce ekler."""
from kit import py, p, box, h3, ol, tw, alg

def ornek(baslik, aciklama, kod, inp=(), ad='ornek.py', sonra=''):
    return '<h4 class="dfo">%s</h4>' % baslik + p(aciklama) + py(kod, inp=inp, name=ad) + (p(sonra) if sonra else '')
def kutu(*orn): return box('tip', 'Daha fazla örnek', ''.join(orn))

E = {}

E['2.6'] = kutu(ornek('Üç kenarı bilinen üçgenin alanı (Heron formülü)',
    'Yüksekliği bilmeden de alan bulunur: önce yarı çevre <code>u = (a + b + c) / 2</code>, sonra <code>alan = √(u·(u−a)·(u−b)·(u−c))</code>. Karekök için <code>** 0.5</code> yeter.',
    'a = 13\nb = 14\nc = 15\nu = (a + b + c) / 2\nalan = (u * (u - a) * (u - b) * (u - c)) ** 0.5\nprint("Yarı çevre:", u)\nprint("Alan:", alan)', ad='heron.py',
    sonra='Kenarları 3, 4, 5 yaparak dene: dik üçgen olduğu için alan 3 · 4 / 2 = 6 çıkmalı.'))

E['2.8'] = kutu(ornek('Kredi taksiti',
    'Bankanın eşit taksit formülü: aylık faiz <code>r</code> ve <code>n</code> ay için <code>taksit = anapara · r · (1+r)ⁿ / ((1+r)ⁿ − 1)</code>. Sonuçları <code>:.2f</code> ile iki ondalıkla yazdırıyoruz.',
    'anapara = float(input("Kredi tutarı (TL): "))\nfaiz = float(input("Aylık faiz (%): "))\nay = int(input("Kaç ay: "))\nr = faiz / 100\nkat = (1 + r) ** ay\ntaksit = anapara * r * kat / (kat - 1)\ntoplam = taksit * ay\nprint(f"Aylık taksit: {taksit:.2f} TL")\nprint(f"Toplam geri ödeme: {toplam:.2f} TL")\nprint(f"Toplam faiz: {toplam - anapara:.2f} TL")',
    inp=['60000', '3', '12'], ad='kredi.py', sonra='Faiz 0 girilirse formül sıfıra böler; Ders 3.2’den sonra bu durumu <code>if</code> ile ayırabilirsin (taksit = anapara / ay).'))

E['3.4'] = kutu(ornek('İkinci dereceden denklem',
    '<code>ax² + bx + c = 0</code> denkleminde önce diskriminant <code>Δ = b² − 4ac</code> bulunur. Δ’nin işaretine göre üç durum var; tam <code>if-elif-else</code> işi.',
    'a = float(input("a: "))\nb = float(input("b: "))\nc = float(input("c: "))\ndelta = b ** 2 - 4 * a * c\nif delta > 0:\n    x1 = (-b + delta ** 0.5) / (2 * a)\n    x2 = (-b - delta ** 0.5) / (2 * a)\n    print("İki farklı kök:", x1, x2)\nelif delta == 0:\n    print("Çakışık iki kök:", -b / (2 * a))\nelse:\n    print("Gerçek kök yok")',
    inp=['1', '-5', '6'], ad='denklem.py', sonra='1, 2, 1 girersen Δ = 0 olur (kök −1); 1, 0, 4 girersen gerçek kök yoktur. Paydadaki <code>(2 * a)</code> parantezini unutma: <code>/ 2 * a</code> önce 2’ye böler, sonra a ile çarpar.'))

E['3.5'] = kutu(
  ornek('Lunapark bileti',
    'Önce boy denetlenir; boy yetiyorsa yaşa göre ücret belirlenir. İkinci karar, birincinin içinde.',
    'boy = int(input("Boyun (cm): "))\nif boy >= 130:\n    yas = int(input("Yaşın: "))\n    if yas < 12:\n        print("Çocuk bileti: 60 TL")\n    elif yas < 18:\n        print("Genç bileti: 90 TL")\n    else:\n        print("Tam bilet: 120 TL")\nelse:\n    print("Bu oyuncak için boyun yetmiyor.")',
    inp=['142', '11'], ad='lunapark.py', sonra='Boyu 120 girersen yaş hiç sorulmaz: iç içe karar gereksiz soruyu da önler.'))

E['3.6'] = kutu(
ornek('Pizza siparişi',
    'Boy fiyatı belirler; ekstra peynirin ücreti de boya göre değişir. Dıştaki karar boyu, içteki karar ekstrayı seçer.',
    'boyut = input("Boy (K/O/B): ").upper()\nekstra = input("Ekstra peynir? (e/h): ").lower()\nif boyut == "K":\n    fiyat = 180\n    if ekstra == "e":\n        fiyat += 20\nelif boyut == "O":\n    fiyat = 240\n    if ekstra == "e":\n        fiyat += 30\nelif boyut == "B":\n    fiyat = 300\n    if ekstra == "e":\n        fiyat += 40\nelse:\n    fiyat = 0\n    print("Geçersiz boy")\nif fiyat > 0:\n    print("Ödenecek:", fiyat, "TL")',
    inp=['o', 'E'], ad='pizza.py', sonra='<code>.upper()</code> ve <code>.lower()</code> sayesinde kullanıcı küçük ya da büyük harf yazabilir (bu dersin konusu).'))

E['4.1'] = kutu(
  ornek('1-2-4-8-…-131072',
    'Her sayı bir öncekinin iki katı. Sayıları tek satırda, aralarına tire koyarak yazdırıp kaç adımda 131072’ye varıldığını sayalım.',
    'sayi = 2\nadim = 1\nsatir = "1"\nwhile sayi <= 131072:\n    satir += "-" + str(sayi)\n    sayi *= 2\n    adim += 1\nprint(satir)\nprint("Adım sayısı:", adim)', ad='ikinin_kuvveti.py',
    sonra='İlk sayı baştan yazılır, her yeni sayının önüne tire konur; böylece sonda fazla tire kalmaz. 131072 = 2¹⁷ olduğu için 18 sayı yazılır.'),
  ornek('Kiriş eğilmesi tablosu',
    'Ucundan yük asılan bir kirişin eğilmesi <code>y = −P·L³ / (3·E·I)</code>. Yükü 0’dan 5 kN’a 0,5 kN adımlarla artırıp tablo yapalım. Adım ondalıklı olduğu için <code>range()</code> yerine <code>while</code> kullanıyoruz.',
    'L = 2.0          # kiriş boyu (m)\nE = 200e9        # çeliğin esneklik modülü (Pa)\nI = 4e-6         # kesit atalet momenti (m⁴)\nP = 0.0          # yük (kN)\nwhile P <= 5.0:\n    y = -(P * 1000) * L ** 3 / (3 * E * I)\n    print(f"{P:4.1f} kN  →  {y * 1000:7.3f} mm")\n    P += 0.5', ad='kiris.py',
    sonra='<code>200e9</code> bilimsel yazımdır: 200 · 10⁹. Yük iki katına çıkınca eğilme de iki katına çıkıyor; tablodan görebilirsin.'))

E['4.3'] = kutu(
  ornek('FizzBuzz',
    'Mülakatların klasik sorusu: 1’den 20’ye say; 3’e bölünene “Fizz”, 5’e bölünene “Buzz”, ikisine birden bölünene “FizzBuzz” yaz. Sıralama önemli: önce 15’e bölünmeyi sor.',
    'for i in range(1, 21):\n    if i % 15 == 0:\n        print("FizzBuzz")\n    elif i % 3 == 0:\n        print("Fizz")\n    elif i % 5 == 0:\n        print("Buzz")\n    else:\n        print(i)', ad='fizzbuzz.py',
    sonra='<code>i % 15</code> sorusunu en alta koyarsan 15 hiçbir zaman “FizzBuzz” olmaz, çünkü önce <code>i % 3 == 0</code> doğru çıkar.'),
  ornek('0–1000 arasında 9’a bölünenler',
    'İki yol: her sayıyı <code>%</code> ile sınamak ya da doğrudan 9’ar 9’ar saymak. İkisi aynı sonucu verir.',
    'adet = 0\ntoplam = 0\nfor i in range(0, 1001):\n    if i % 9 == 0:\n        adet += 1\n        toplam += i\nprint("1. yol:", adet, "sayı, toplamı", toplam)\n\nadet = 0\nfor i in range(0, 1001, 9):\n    adet += 1\nprint("2. yol:", adet, "sayı")\nprint("Son üç:", i - 18, i - 9, i)', ad='dokuz.py',
    sonra='İkinci yol 1001 tur yerine 112 tur döner: aynı işi daha az adımda yapmak da algoritma düşüncesidir.'),
  ornek('Permütasyon P(n, r)',
    '<code>n</code> kişiden <code>r</code> kişinin sıralı dizilişi: <code>n · (n−1) · … · (n−r+1)</code>. Çarpımı döngüyle kuruyoruz.',
    'n = int(input("n: "))\nr = int(input("r: "))\nsonuc = 1\nfor i in range(n, n - r, -1):\n    sonuc *= i\nprint(f"P({n}, {r}) =", sonuc)', inp=['7', '3'], ad='permutasyon.py',
    sonra='7 kişilik sınıftan başkan, başkan yardımcısı ve sekreter 7 · 6 · 5 = 210 farklı şekilde seçilir. Ders 6.6’da <code>math.perm(7, 3)</code> aynı sonucu verir.'),
  ornek('Parçalı hareket: yol denklemi',
    'Bir araç ilk 4 saniye sabit 20 m/s hızla gidiyor (<code>x = 20t</code>), sonra hızlanıyor (<code>x = 2t² + 4t + 32</code>). Her saniyedeki konumu yazdıralım; hangi formülün geçerli olduğuna <code>if</code> karar verir.',
    'for t in range(0, 10):\n    if t <= 4:\n        x = 20 * t\n    else:\n        x = 2 * t ** 2 + 4 * t + 32\n    print(f"t = {t} s  x = {x} m")', ad='yol.py',
    sonra='t = 4’te iki formül de 80 m verir; bu yüzden araç bir yerden bir yere “sıçramaz”.'))

E['4.5'] = kutu(ornek('Yıldızlı şekiller',
    'Dıştaki döngü satırları, içteki döngü (ya da yazı çarpımı) sütunları üretir. Dört şekil: dolu kare, içi boş kare, ters üçgen ve piramit.',
    'n = 4\nprint("Dolu kare")\nfor i in range(n):\n    for j in range(n):\n        print("*", end=" ")\n    print()\n\nprint("İçi boş kare")\nfor i in range(n):\n    for j in range(n):\n        if i == 0 or i == n - 1 or j == 0 or j == n - 1:\n            print("*", end=" ")\n        else:\n            print(" ", end=" ")\n    print()\n\nprint("Ters üçgen")\nfor i in range(n, 0, -1):\n    print("*" * i)\n\nprint("Piramit")\nfor i in range(1, n + 1):\n    print(" " * (n - i) + "*" * (2 * i - 1))', ad='sekiller.py',
    sonra='İçi boş karede bir hücre ancak kenardaysa yıldızdır: ilk ya da son satır, ilk ya da son sütun. Piramitte i. satırda <code>n − i</code> boşluk ve <code>2i − 1</code> yıldız var.'))

E['5.8'] = kutu(ornek('Adam asmaca',
    'Bilinen harfleri bir <b>küme</b>de tutuyoruz: aynı harf iki kez söylense de bir kez sayılır ve “bu harf var mı?” sorusu hızlıdır. Kelime, kümedeki harflerle tamamen açılınca oyun biter.',
    'kelime = "python"\nbilinen = set()\nhak = 6\nwhile hak > 0:\n    gorunen = ""\n    for h in kelime:\n        if h in bilinen:\n            gorunen += h\n        else:\n            gorunen += "_"\n    print(gorunen, "| hak:", hak)\n    if "_" not in gorunen:\n        print("Kazandın!")\n        break\n    harf = input("Harf: ").lower()\n    if harf in bilinen:\n        print("Bunu zaten söyledin.")\n    elif harf in kelime:\n        bilinen.add(harf)\n    else:\n        hak -= 1\n        print("Yok!")\nelse:\n    print("Kaybettin. Kelime:", kelime)',
    inp=['p', 'a', 'o', 'o', 'n', 't', 'y', 'h'], ad='adam_asmaca.py',
    sonra='Kelimeyi listeden rastgele seçmek için Ders 6.6’daki <code>random.choice(["python", "liste", "sozluk"])</code> kullanılır. <code>while … else</code>: döngü <code>break</code> olmadan biterse <code>else</code> çalışır.'))

E['5.9'] = kutu(ornek('İç içe listeyi düzleştirmek',
    'Şubelerin not listeleri tek listede birleşsin. İç içe iki döngü: dıştaki şubeleri, içteki notları dolaşır.',
    'subeler = [[70, 85], [90], [55, 60, 100]]\nduz = []\nfor sube in subeler:\n    for puan in sube:\n        duz.append(puan)\nprint(duz)\nprint("Ortalama:", sum(duz) / len(duz))\n\n# aynı iş liste üreteciyle (Ders 5.10)\nprint([puan for sube in subeler for puan in sube])', ad='duzlestir.py',
    sonra='<code>duz += sube</code> da olurdu; ama <code>duz.append(sube)</code> yazarsan listenin içine liste eklersin, düzleşmez.'))

E['6.6'] = kutu(
  ornek('Dereceyi radyan ve grada çevirmek',
    'Tam açı 360 derece = 2π radyan = 400 grad. <code>math</code> modülünde dönüşüm hazırdır; grad için orantı kurarız.',
    'import math\n\ndef donustur(derece):\n    radyan = math.radians(derece)\n    grad = derece * 400 / 360\n    return radyan, grad\n\nfor d in (90, 180, 45):\n    r, g = donustur(d)\n    print(f"{d} derece = {r:.4f} radyan = {g:.1f} grad")', ad='aci.py',
    sonra='<code>math.radians(d)</code>, <code>d * math.pi / 180</code> ile aynıdır. Geri çevirmek için <code>math.degrees()</code>.'),
  ornek('Eğik atış',
    'Top 30 m/s hızla, yatayla 45° açıyla atılıyor. Konum <code>x = v·cos(α)·t</code>, <code>y = v·sin(α)·t − g·t²/2</code>. Top yere düşene kadar her yarım saniyede konumu ve en yüksek noktayı bulalım.',
    'import math\n\nv, aci, g = 30, 45, 9.8\nvx = v * math.cos(math.radians(aci))\nvy = v * math.sin(math.radians(aci))\nt = 0.0\nen_yuksek = 0\nwhile True:\n    x = vx * t\n    y = vy * t - g * t ** 2 / 2\n    if y < 0:\n        break\n    en_yuksek = max(en_yuksek, y)\n    print(f"t={t:3.1f}  x={x:5.1f} m  y={y:5.1f} m")\n    t += 0.5\nprint(f"En yüksek nokta ≈ {en_yuksek:.1f} m")\nprint(f"Formülle: {vy ** 2 / (2 * g):.1f} m, menzil: {2 * vx * vy / g:.1f} m")', ad='atis.py',
    sonra='Yarım saniyelik adımlarla bulunan en yüksek nokta formülün verdiğinden biraz küçüktür: tepe noktası tam bir ölçüm anına denk gelmez. Adımı 0.1 yap, farkın küçüldüğünü gör.'))

E['6.7'] = kutu(ornek('Yaş hesaplamak',
    'Yaş yalnızca yıl farkı değildir: bu yıl doğum günü henüz gelmediyse bir çıkarılır. Karşılaştırmayı (ay, gün) demetleriyle yaparız. Çıktı değişmesin diye bugünü elle veriyoruz; gerçek programda <code>date.today()</code> kullanılır.',
    'from datetime import date\n\ndef yas_hesapla(dogum, bugun):\n    yas = bugun.year - dogum.year\n    if (bugun.month, bugun.day) < (dogum.month, dogum.day):\n        yas -= 1\n    return yas\n\nbugun = date(2026, 12, 18)\nprint(yas_hesapla(date(2011, 5, 23), bugun))\nprint(yas_hesapla(date(2011, 12, 25), bugun))\nprint("Yaşanan gün:", (bugun - date(2011, 5, 23)).days)', ad='yas.py',
    sonra='İkinci kişi de 2011’de doğdu ama doğum günü (25 Aralık) 18 Aralık’tan sonra geldiği için henüz 14 yaşında.'))

E['4.2'] = box('warn', 'Hata ayıklama: hatayı bulmanın yolu',
    p('Program yazan herkes hata yapar; iyi programcı hatayı <b>hızlı bulan</b>dır. Üç tür hata vardır:') +
    tw(['Tür', 'Ne olur?', 'Örnek'], [['Yazım (sözdizimi) hatası', 'Program hiç başlamaz; Python satırı gösterir.', 'Unutulan <code>:</code>, kapanmayan parantez → <code>SyntaxError</code>'],
        ['Çalışma zamanı hatası', 'Program başlar, hatalı satıra gelince durur.', 'Sıfıra bölme, sayı yerine yazı → <code>ZeroDivisionError</code>, <code>ValueError</code>'],
        ['Mantık hatası', 'Program çalışır, hata vermez ama <b>sonuç yanlıştır</b>. En sinsi türdür.', 'Toplamı döngünün içinde sıfırlamak, <code>&lt;</code> yerine <code>&lt;=</code>']]) +
    h3('1. Hata mesajını sondan başa oku') +
    p('IDLE’da ya da Thonny’de bir çalışma zamanı hatası şöyle görünür:') +
    alg('Traceback (most recent call last):\n  File "ortalama.py", line 4, in <module>\n    print(toplam / adet)\nZeroDivisionError: division by zero', name='Hata mesajı') +
    p('Son satır <b>hatanın türü</b> ve kısa açıklamasıdır (sıfıra bölme). Üstündeki satır hatanın <b>nerede</b> olduğunu söyler: 4. satır, <code>print(toplam / adet)</code>. Önce o satıra git; asıl neden çoğu zaman o satırda ya da hemen öncesindedir (burada <code>adet</code> neden 0 kaldı?).') +
    h3('2. Mantık hatasını print ile izle') +
    p('Şu program 1’den 5’e kadar olan sayıların toplamını (15) bulmalı ama 5 yazıyor. Hata mesajı yok; nerede yanlış?') +
    py('for i in range(1, 6):\n    toplam = 0\n    toplam += i\nprint(toplam)', name='hatali_toplam.py') +
    p('Döngünün içine geçici bir <code>print</code> koyup her turda değerlere bak (iz tablosu, Ders 1.1):') +
    py('for i in range(1, 6):\n    toplam = 0\n    toplam += i\n    print("tur", i, "toplam", toplam)   # geçici kontrol satırı\nprint(toplam)', name='izle.py') +
    p('Toplam her turda sıfırlanıyor: <code>toplam = 0</code> döngünün <b>önüne</b> alınmalı. Hatayı bulunca kontrol satırını sil.') +
    h3('3. Adım adım çalıştır') +
    p('Thonny’de <b>Debug</b> (böcek simgesi), IDLE’da <b>Debug → Debugger</b> ile program satır satır yürütülür ve her adımda değişkenlerin değeri görünür. Uzun döngülerde <code>print</code> daha pratik, karmaşık kararlarda adım adım çalıştırmak daha öğreticidir.') +
    h3('Hata ayıklama sırası') +
    ol('Mesajı oku: tür ve satır numarası.', 'O satıra ve bir önceki satırlara bak.', 'Ne olması gerektiğini tahmin et (elle hesapla).', 'Şüpheli yerlere <code>print</code> koyup değerleri gör.', 'Tek bir şeyi değiştir, tekrar çalıştır; düzelince kontrol satırlarını sil.'))

KONUM = '<div class="box tip"><div class="lbl">Sonraki derse köprü</div>'
def ekle(d):
    """ders sözlüğünün html'ine, varsa, “Daha fazla örnek” kutusunu köprüden önce ekler"""
    import seviye_proje
    k = E.get(d['num'], '') + seviye_proje.P.get(d['num'], '')
    if not k: return d
    h = d['html']
    d['html'] = h.replace(KONUM, k + KONUM, 1) if KONUM in h else h + k
    return d
