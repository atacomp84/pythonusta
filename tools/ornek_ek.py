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
    'Bunu iki yoldan yapabilirsin: ya her sayıyı <code>%</code> ile sınarsın ya da doğrudan 9’ar 9’ar sayarsın. İkisi de aynı sonucu verir.',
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
    sonra='Kelimeyi listeden rastgele seçmek için Ders 6.6’daki <code>random.choice(["python", "liste", "sozluk"])</code> kullanılır. Programın sonundaki <code>while … else</code> yapısında <code>else</code>, döngü <code>break</code> olmadan biterse çalışır; yani haklar tükenince “Kaybettin” yazılır.'))

E['5.9'] = kutu(ornek('İç içe listeyi düzleştirmek',
    'Şubelerin not listelerini tek bir listede birleştirmek istiyoruz. Bunun için iç içe iki döngü kurarız: dıştaki döngü şubeleri, içteki döngü o şubenin notlarını dolaşır.',
    'subeler = [[70, 85], [90], [55, 60, 100]]\nduz = []\nfor sube in subeler:\n    for puan in sube:\n        duz.append(puan)\nprint(duz)\nprint("Ortalama:", sum(duz) / len(duz))\n\n# aynı iş liste üreteciyle (Ders 5.10)\nprint([puan for sube in subeler for puan in sube])', ad='duzlestir.py',
    sonra='<code>duz += sube</code> da olurdu; ama <code>duz.append(sube)</code> yazarsan listenin içine liste eklersin, düzleşmez.'))

E['6.6'] = kutu(
  ornek('Dereceyi radyan ve grada çevirmek',
    'Tam açı 360 derece = 2π radyan = 400 grad. <code>math</code> modülünde dönüşüm hazırdır; grad için orantı kurarız.',
    'import math\n\ndef donustur(derece):\n    radyan = math.radians(derece)\n    grad = derece * 400 / 360\n    return radyan, grad\n\nfor d in (90, 180, 45):\n    r, g = donustur(d)\n    print(f"{d} derece = {r:.4f} radyan = {g:.1f} grad")', ad='aci.py',
    sonra='<code>math.radians(d)</code>, <code>d * math.pi / 180</code> ile aynıdır. Radyanı dereceye geri çevirmek için <code>math.degrees()</code> kullanılır.'),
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

E['6.8'] = kutu(
  ornek('Bozuk satırları atlayarak ortalama',
    'Öğretmen notları virgülle yazmış ama arada yanlış girilmiş değerler var. <code>try</code> döngünün <b>içinde</b> olunca hatalı değer atlanır, döngü durmaz.',
    'giris = "70, 85, yetmiş, 90, , 100"\ntoplam = 0\nadet = 0\natlanan = 0\nfor parca in giris.split(","):\n    try:\n        puan = int(parca)\n    except ValueError:\n        atlanan += 1\n        continue\n    toplam += puan\n    adet += 1\nprint("Geçerli not:", adet, "| Atlanan:", atlanan)\nprint("Ortalama:", toplam / adet)', ad='guvenli_ortalama.py',
    sonra='<code>int(" 85")</code> baştaki boşluğa takılmaz; ama <code>"yetmiş"</code> ve boş parça <code>ValueError</code> verir. <code>try</code> döngünün dışında olsaydı ilk hatada bütün döngü biterdi.'),
  ornek('Sözlükte olmayan anahtar: KeyError',
    'Kantinde olmayan bir ürün sorulunca sözlük <code>KeyError</code> verir. Bunu da yakalayabiliriz.',
    'fiyat = {"simit": 15, "ayran": 20, "tost": 45}\nfor istek in ["tost", "pizza", "ayran"]:\n    try:\n        print(istek, fiyat[istek], "TL")\n    except KeyError:\n        print(istek, "kantinde yok")', ad='kantin.py',
    sonra='Aynı işi <code>fiyat.get(istek)</code> ile de yapabilirsin (Ders 5.7). <code>try</code> özellikle bir işlemin birçok yerinde hata çıkabiliyorsa kullanışlıdır.'),
  ornek('Hata mesajını yakalamak: except … as',
    '<code>except ValueError as hata:</code> yazınca Python’un kendi açıklaması <code>hata</code> değişkenine girer; kullanıcıya ya da kayda yazdırılabilir.',
    'for deger in ["42", "4,5", "on"]:\n    try:\n        print(int(deger) * 2)\n    except ValueError as hata:\n        print("Olmadı →", hata)', ad='hata_mesaji.py',
    sonra='Bu kalıbı seviyenin sonundaki hesap makinesi projesinde de göreceksin.'))

E['7.1'] = kutu(
  ornek('Metin istatistiği: satır, kelime, en sık kelime',
    'Bir dosyayı okuyup kaç satır ve kaç kelime olduğunu, en çok geçen kelimeyi bulalım. Sayma işini sözlük yapar (Ders 5.7).',
    'with open("siir.txt", "w", encoding="utf-8") as d:\n    d.write("deniz mavi gök mavi\\nkuşlar uçar gökte\\nmavi mavi dalgalar\\n")\n\nsatir_sayisi = 0\nsayac = {}\nwith open("siir.txt", encoding="utf-8") as d:\n    for satir in d:\n        satir_sayisi += 1\n        for kelime in satir.split():\n            sayac[kelime] = sayac.get(kelime, 0) + 1\nen_sik = max(sayac, key=sayac.get)\nprint("Satır:", satir_sayisi)\nprint("Kelime:", sum(sayac.values()))\nprint("En sık:", en_sik, sayac[en_sik], "kez")', ad='metin_istatistik.py',
    sonra='<code>max(sayac, key=sayac.get)</code>: anahtarları, sözlükteki değerlerine göre karşılaştırır ve en büyüğünü verir.'),
  ornek('Bir dosyadan okuyup başka dosyaya yazmak',
    'Not listesinden geçenleri <code>gecenler.txt</code>, kalanları <code>kalanlar.txt</code> dosyasına ayıralım. Üç dosya aynı anda açık olabilir.',
    'with open("sinav_sonuclari.txt", "w", encoding="utf-8") as d:\n    d.write("Ali;70\\nEce;95\\nCan;40\\nSu;48\\nMert;50\\n")\n\nwith open("sinav_sonuclari.txt", encoding="utf-8") as kaynak, \\\n     open("gecenler.txt", "w", encoding="utf-8") as gec, \\\n     open("kalanlar.txt", "w", encoding="utf-8") as kal:\n    for satir in kaynak:\n        ad, puan = satir.strip().split(";")\n        if int(puan) >= 50:\n            gec.write(ad + "\\n")\n        else:\n            kal.write(ad + "\\n")\n\nfor dosya in ["gecenler.txt", "kalanlar.txt"]:\n    with open(dosya, encoding="utf-8") as d:\n        print(dosya, "→", d.read().split())', ad='ayir.py',
    sonra='Satır sonundaki <code>\\</code> uzun satırı bölmeye yarar; üç <code>open</code> tek <code>with</code> içinde.'),
  ornek('Program kaç kez açıldı? (kalıcı sayaç)',
    'Değişkenler program kapanınca silinir; dosya kalır. Sayacı dosyada tutarsak her açılışta kaldığı yerden devam eder. Dosya ilk açılışta yoktur; <code>FileNotFoundError</code> ile sıfırdan başlarız.',
    'def acilis():\n    try:\n        with open("acilis_sayaci.txt", encoding="utf-8") as d:\n            sayi = int(d.read())\n    except FileNotFoundError:\n        sayi = 0\n    sayi += 1\n    with open("acilis_sayaci.txt", "w", encoding="utf-8") as d:\n        d.write(str(sayi))\n    print(f"Bu program {sayi}. kez açıldı")\n\nacilis()   # programı üç kez açmış gibi\nacilis()\nacilis()', ad='sayac.py',
    sonra='Kendi bilgisayarında fonksiyonu bir kez çağır ve programı birkaç kez çalıştır: sayı her seferinde artar. <code>acilis_sayaci.txt</code> dosyasını silersen 1’den başlar.'))

E['7.2'] = kutu(
  ornek('Kaydı güncellemek: yükle → değiştir → kaydet',
    'JSON dosyasındaki veriyi değiştirmenin tek yolu budur: hepsini yükle, bellekte değiştir, hepsini geri yaz.',
    'import json\n\nwith open("not_defteri.json", "w", encoding="utf-8") as d:\n    json.dump({"Ali": [70], "Ece": [95, 85]}, d, ensure_ascii=False)\n\nwith open("not_defteri.json", encoding="utf-8") as d:\n    sinif = json.load(d)\nsinif["Ali"].append(90)      # Ali’ye yeni not\nsinif["Can"] = [60]          # yeni öğrenci\nwith open("not_defteri.json", "w", encoding="utf-8") as d:\n    json.dump(sinif, d, ensure_ascii=False, indent=2)\n\nwith open("not_defteri.json", encoding="utf-8") as d:\n    for ad, notlar in json.load(d).items():\n        print(ad, notlar)', ad='guncelle.py',
    sonra='<code>"w"</code> kipi dosyayı baştan yazar; bu yüzden önce okuyup sonra <b>bütün</b> veriyi geri yazıyoruz. Sadece yeni notu yazsaydık eski kayıtlar silinirdi.'),
  ornek('Rehberde arama',
    'Rehber bir sözlük olarak kaydedilir; aranan ad <code>.get()</code> ile bulunur, yoksa uyarı verilir.',
    'import json\n\nrehber = {"Ayşe": "0555 111 22 33", "Mehmet": "0532 444 55 66"}\nwith open("telefonlar.json", "w", encoding="utf-8") as d:\n    json.dump(rehber, d, ensure_ascii=False, indent=2)\n\nwith open("telefonlar.json", encoding="utf-8") as d:\n    rehber = json.load(d)\nfor aranan in ["mehmet", "Zeynep"]:\n    tel = rehber.get(aranan.capitalize())\n    print(aranan, "→", tel if tel else "kayıtlı değil")', ad='rehber_ara.py',
    sonra='<code>.capitalize()</code> ilk harfi büyütür; kullanıcı “mehmet” yazsa da kayıt bulunur.'),
  ornek('Ayarlar dosyası: varsayılanlar + kayıtlı ayarlar',
    'Oyunların ayar dosyası gibi: her ayarın bir varsayılanı vardır, kullanıcı değiştirdiği ayarları kaydeder. Açılışta ikisi birleştirilir.',
    'import json\n\nVARSAYILAN = {"ses": 50, "zorluk": "orta", "tema": "açık"}\n\nwith open("oyun_ayarlari.json", "w", encoding="utf-8") as d:\n    json.dump({"tema": "koyu"}, d, ensure_ascii=False)   # kullanıcı yalnız temayı değiştirmiş\n\nayarlar = dict(VARSAYILAN)          # kopyası\ntry:\n    with open("oyun_ayarlari.json", encoding="utf-8") as d:\n        ayarlar.update(json.load(d))\nexcept FileNotFoundError:\n    pass\nprint(ayarlar)', ad='ayarlar.py',
    sonra='<code>update</code>, kayıtlı ayarları varsayılanların üstüne yazar. <code>dict(VARSAYILAN)</code> kopya alır; asıl varsayılanlar bozulmaz (Ders 5.9).'))

E['7.3'] = kutu(
  ornek('Nesneyi yazdırmak: __str__',
    'Nesneyi <code>print</code> ile yazdırınca <code>&lt;__main__.Kitap object at 0x…&gt;</code> gibi anlamsız bir yazı çıkar. <code>__str__</code> metodu nesnenin nasıl yazılacağını belirler.',
    'class Kitap:\n    def __init__(self, ad, yazar, sayfa):\n        self.ad = ad\n        self.yazar = yazar\n        self.sayfa = sayfa\n\n    def __str__(self):\n        return f"{self.ad} ({self.yazar}, {self.sayfa} sayfa)"\n\nk = Kitap("Kayıp Ada", "Elif Yazar", 180)\nprint(k)\nprint("Okuduğum kitap:", k)', ad='kitap.py',
    sonra='<code>__init__</code> gibi <code>__str__</code> da Python’un özel adlarından biridir: biz çağırmayız, <code>print</code> çağırır. Mutlaka bir yazı <code>return</code> etmelidir.'),
  ornek('Kütüphane: nesnenin durumu değişir',
    'Kitap ödünç verilince durumu değişir; ödünçteki kitap ikinci kez verilemez. Metotlar nesnenin durumunu kontrol eder.',
    'class Kitap:\n    def __init__(self, ad):\n        self.ad = ad\n        self.kimde = None\n\n    def odunc_ver(self, ogrenci):\n        if self.kimde:\n            print(self.ad, "şu an", self.kimde, "adlı öğrencide")\n        else:\n            self.kimde = ogrenci\n            print(self.ad, "→", ogrenci)\n\n    def iade_et(self):\n        print(self.ad, "iade edildi")\n        self.kimde = None\n\nk = Kitap("Simyacı")\nk.odunc_ver("Ece")\nk.odunc_ver("Can")\nk.iade_et()\nk.odunc_ver("Can")', ad='kutuphane.py',
    sonra='<code>None</code> “henüz değer yok” demektir; <code>if self.kimde:</code> satırında <code>None</code> yanlış sayılır.'),
  ornek('Nesneleri tutan nesne: sınıf listesi',
    'Bir <code>Sinif</code> nesnesi, içinde <code>Ogrenci</code> nesnelerinden oluşan bir liste tutar. Büyük programlar böyle, küçük nesnelerin birleşmesiyle kurulur.',
    'class Ogrenci:\n    def __init__(self, ad, puan):\n        self.ad = ad\n        self.puan = puan\n\nclass Sinif:\n    def __init__(self, adi):\n        self.adi = adi\n        self.ogrenciler = []\n\n    def ekle(self, ogrenci):\n        self.ogrenciler.append(ogrenci)\n\n    def ortalama(self):\n        return sum(o.puan for o in self.ogrenciler) / len(self.ogrenciler)\n\n    def birinci(self):\n        en_iyi = self.ogrenciler[0]\n        for o in self.ogrenciler:\n            if o.puan > en_iyi.puan:\n                en_iyi = o\n        return en_iyi\n\nsinif = Sinif("9-A")\nfor ad, puan in [("Ali", 70), ("Ece", 95), ("Can", 80)]:\n    sinif.ekle(Ogrenci(ad, puan))\nprint(sinif.adi, "ortalaması:", round(sinif.ortalama(), 1))\nprint("Birinci:", sinif.birinci().ad)', ad='sinif_listesi.py',
    sonra='<code>o.puan</code>: listedeki her eleman bir nesne olduğu için özelliğine nokta ile ulaşırız. <code>birinci()</code> sayının değil <b>nesnenin</b> kendisini döndürür; adını <code>.ad</code> ile alıyoruz.'),
  ornek('Oyun karakteri: sınırlar içinde kalan değer',
    'Can puanı 0’ın altına düşmemeli, 100’ü geçmemeli. Bu kuralı metotların içine koyarsak programın hiçbir yerinde bozulamaz.',
    'class Karakter:\n    def __init__(self, ad):\n        self.ad = ad\n        self.can = 100\n\n    def hasar_al(self, miktar):\n        self.can = max(0, self.can - miktar)\n\n    def iyiles(self, miktar):\n        self.can = min(100, self.can + miktar)\n\n    def yasiyor_mu(self):\n        return self.can > 0\n\nk = Karakter("Kaşif")\nk.hasar_al(30)\nk.iyiles(50)\nprint(k.ad, k.can)\nk.hasar_al(120)\nprint(k.ad, k.can, "yaşıyor" if k.yasiyor_mu() else "oyun bitti")', ad='karakter.py',
    sonra='İyileşme 70 + 50 = 120 değil, en çok 100 olur; ağır hasar −20 değil, 0 olur. <code>min</code> ve <code>max</code> değeri sınırda tutar.'))

KONUM = '<div class="box tip"><div class="lbl">Sonraki derse köprü</div>'
def ekle(d):
    """ders sözlüğünün html'ine, varsa, “Daha fazla örnek” kutusunu köprüden önce ekler"""
    import seviye_proje
    k = E.get(d['num'], '') + seviye_proje.P.get(d['num'], '')
    if not k: return d
    h = d['html']
    d['html'] = h.replace(KONUM, k + KONUM, 1) if KONUM in h else h + k
    return d
