# -*- coding: utf-8 -*-
"""Alıştırma bankası: her dersin çözümlü, kendini kontrol eden soruları. Kodlu soruların cevabı derlemede kod çalıştırılarak bulunur."""
from kit import *
def onc(ifade, adim):   # işlem önceliği sorusu: cevap Python'la hesaplanır
    v = eval(ifade); v = int(v) if isinstance(v, float) and v == int(v) else v
    v = {True: 'Doğru', False: 'Yanlış'}.get(v, v) if isinstance(v, bool) else v
    return hesap('<code>%s</code> işleminin sonucu nedir?' % E(ifade), [('Sonuç', v)], [adim])

A = [
 seti('iz', '1.1', 'Algoritmayı izlemek', 'Her soruda algoritmayı satır satır uygula; değişkenlerin son değerini yaz.', [
  hesap('1. a = 6 · 2. b = 4 · 3. toplam = a + b · 4. toplam yaz. Ekrana ne yazılır?', [('Ekran', 10)], ['toplam = 6 + 4 = 10.']),
  hesap('1. kenar = 7 · 2. alan = kenar * kenar · 3. cevre = 4 * kenar. alan ve cevre kaç olur?', [('alan', 49), ('cevre', 28)], ['alan = 7 * 7 = 49; cevre = 4 * 7 = 28.']),
  hesap('1. not1 = 50 · 2. not2 = 90 · 3. ort = (not1 + not2) / 2 · 4. ort yaz. Ekrana ne yazılır?', [('Ekran', 70)], ['(50 + 90) / 2 = 140 / 2 = 70.']),
  hesap('1. x = 5 · 2. y = x * 2 · 3. x = y + 1. Son durumda x ve y kaçtır?', [('x', 11), ('y', 10)], ['y = 10 olur; sonra x’e 10 + 1 = 11 konur. y değişmez.']),
  hesap('1. fiyat = 15 · 2. adet = 4 · 3. tutar = fiyat * adet · 4. indirimli = tutar - 10. indirimli kaçtır?', [('indirimli', 50)], ['tutar = 60; indirimli = 60 − 10 = 50.']),
  hesap('1. a = 3 · 2. b = a · 3. a = 8. Son durumda b kaçtır?', [('b', 3)], ['b’ye a’nın o andaki değeri (3) kopyalandı; a sonradan değişse de b aynı kalır.'])]),
 seti('oncelik', '1.2', 'İşlem önceliği', 'Önce parantez, sonra üs, sonra çarpma ve bölme, en son toplama ve çıkarma. Aynı öncelikte soldan sağa. Karşılaştırma sorularında Doğru ya da Yanlış yaz.', [
  onc('8 + 2 * 5', 'Önce çarpma: 2 * 5 = 10; 8 + 10 = 18.'), onc('(8 + 2) * 5', 'Önce parantez: 10; 10 * 5 = 50.'), onc('20 - 8 + 3', 'Soldan sağa: 12 + 3 = 15.'),
  onc('20 + 16 / 4 - 10 * 1 + 5', '16 / 4 = 4, 10 * 1 = 10; 20 + 4 − 10 + 5 = 19.'), onc('4 * 2 ** 3 - 30 + 2', 'Üs: 8; 4 * 8 = 32; 32 − 30 + 2 = 4.'), onc('16 / 4 ** 2 + 5', 'Üs: 16; 16 / 16 = 1; 1 + 5 = 6.'),
  onc('100 / 5 * 2', 'Soldan sağa: 20 * 2 = 40.'), onc('100 / (5 * 2)', 'Parantez: 10; 100 / 10 = 10.'), onc('3 ** 2 + 4 * (6 - 2) / 8', 'Parantez 4; üs 9; 4 * 4 = 16; 16 / 8 = 2; 9 + 2 = 11.'),
  onc('3 + 4 > 2 * 3', '7 > 6 → Doğru.'), onc('7 * 2 >= 15 - 1', '14 >= 14 → Doğru.'), onc('5 > 3 and 2 > 4', 'Doğru and Yanlış → Yanlış.'), onc('5 > 3 or 2 > 4', 'Doğru or Yanlış → Doğru.'), onc('10 - 2 * 3 == 4', '10 − 6 = 4; 4 == 4 → Doğru.')]),
 seti('sema', '1.3', 'Akış şemasını izlemek', 'Şemayı yukarıdan aşağı izle ve ekrana yazılan değeri bul.', [
  hesap('Başla → a oku → kare = a * a → kare yaz → Bitir. a = 9 girilirse ekrana ne yazılır?', [('Ekran', 81)], ['kare = 9 * 9 = 81.']),
  hesap('Başla → not1, not2 oku → ortalama = (not1 + not2) / 2 → ortalama yaz → Bitir. 70 ve 90 girilirse?', [('Ekran', 80)], ['(70 + 90) / 2 = 80.']),
  hesap('Başla → kenar1, kenar2 oku → alan = kenar1 * kenar2 → cevre = 2 * (kenar1 + kenar2) → alan ve cevre yaz. 3 ve 5 girilirse?', [('alan', 15), ('cevre', 16)], ['alan = 15; cevre = 2 * 8 = 16.']),
  hesap('Başla → c oku → f = c * 9 / 5 + 32 → f yaz → Bitir. c = 10 girilirse?', [('Ekran', 50)], ['10 * 9 = 90; 90 / 5 = 18; 18 + 32 = 50.']),
  hesap('“toplam = a + b” adımı hangi şekle yazılır? (oval / paralelkenar / dikdörtgen / eşkenar dörtgen)', [('Şekil', 'dikdörtgen')], ['Hesaplar işlem kutusuna, yani dikdörtgene yazılır.']),
  hesap('“sonuc yaz” adımı hangi şekle yazılır?', [('Şekil', 'paralelkenar')], ['Giriş ve çıkış adımları paralelkenara yazılır.'])]),
 seti('karar', '1.4', 'Kararı izlemek', 'Soruyu sor, Evet ya da Hayır yolunu seç; sınır değerlere dikkat et.', [
  hesap('ortalama &gt;= 50 ise “Geçtiniz”, değilse “Kaldınız”. Ortalama 50 ise ekrana ne yazılır?', [('Ekran', 'Geçtiniz')], ['50 &gt;= 50 doğrudur.']),
  hesap('ortalama &gt; 50 ise “Geçtiniz”, değilse “Kaldınız”. Ortalama 50 ise ekrana ne yazılır?', [('Ekran', 'Kaldınız')], ['50 &gt; 50 yanlıştır; sınır değerde &gt; ile &gt;= farklı sonuç verir.']),
  hesap('sicaklik &gt;= 100 ise “Gaz”; değilse sicaklik &gt; 0 ise “Sıvı”; değilse “Katı”. sicaklik = 0 için?', [('Ekran', 'Katı')], ['İlk soru Hayır; 0 &gt; 0 da Hayır → Katı.']),
  hesap('Aynı algoritmada sicaklik = 100 için?', [('Ekran', 'Gaz')], ['100 &gt;= 100 Evet.']),
  hesap('ort &gt;= 85 “Takdir”; değilse ort &gt;= 70 “Teşekkür”; değilse ort &gt;= 50 “Geçtiniz”; değilse “Kaldınız”. ort = 84 için?', [('Ekran', 'Teşekkür')], ['84 &gt;= 85 Hayır; 84 &gt;= 70 Evet.']),
  hesap('sayi1 = 4, sayi2 = 9. “sayi1 &gt; sayi2 ?” Evet ise sonuc = sayi1, Hayır ise sonuc = sayi2. sonuc kaçtır?', [('sonuc', 9)], ['4 &gt; 9 Hayır → sonuc = 9.']),
  hesap('puan &lt; 0 or puan &gt; 100 ise “Hatalı giriş”, değilse “Geçerli”. puan = 100 için?', [('Ekran', 'Geçerli')], ['100 &lt; 0 Yanlış, 100 &gt; 100 Yanlış → koşul Yanlış.'])]),
 seti('dongu', '1.5', 'Döngüyü izlemek', 'Sayaç nerede başlıyor, koşul ne, her turda nasıl değişiyor? Tur tur izle.', [
  hesap('sayac = 0; sayac &lt; 5 olduğu sürece: “Merhaba” yaz, sayac = sayac + 1. Kaç kez “Merhaba” yazılır?', [('Kaç kez', 5)], ['sayac 0, 1, 2, 3, 4 değerlerinde koşul doğru.']),
  hesap('sayac = 1; sayac &lt;= 20 olduğu sürece: sayac yaz, sayac = sayac + 1. Son yazılan sayı kaçtır?', [('Son sayı', 20)], ['20 &lt;= 20 doğru; 20 yazılır, sonra sayac 21 olur ve çıkılır.']),
  hesap('sayac = 2; sayac &lt;= 10 olduğu sürece: sayac = sayac + 2. Döngü kaç kez döner?', [('Kaç kez', 5)], ['sayac 2, 4, 6, 8, 10 değerlerinde koşul doğru.']),
  hesap('sayac = 1, toplam = 0; sayac &lt;= 4 olduğu sürece: toplam = toplam + sayac, sayac = sayac + 1. toplam kaç olur?', [('toplam', 10)], ['1 + 2 + 3 + 4 = 10.']),
  hesap('sayac = 10; sayac &gt; 0 olduğu sürece: sayac yaz, sayac = sayac - 3. Ekrana kaç sayı yazılır?', [('Kaç sayı', 4)], ['10, 7, 4, 1 yazılır; sonra sayac −2 olur.']),
  hesap('i = 1, toplam = 0; i &lt;= 6 olduğu sürece: i % 2 == 0 ise toplam = toplam + i; i = i + 1. toplam kaç olur?', [('toplam', 12)], ['Çift sayılar toplanır: 2 + 4 + 6 = 12.']),
  hesap('Notlar sırayla 70, 40, 55, 90, 30. “puan &lt; 60 ise kalan = kalan + 1, değilse gecen = gecen + 1”. gecen ve kalan kaçtır?', [('gecen', 2), ('kalan', 3)], ['60 ve üstü: 70, 90 → 2; altı: 40, 55, 30 → 3.'])]),

 seti('calistir', '2.1', 'Satır satır çalıştırma', 'Yorumlayıcı programı yukarıdan aşağı, satır satır çalıştırır.', [
  cikti('Bu program ekrana ne yazar?', 'print("Bir")\nprint("İki")', acikla='Her print bir satır yazar.'),
  cikti('Bu program ikinci satırda durur. Hata türünü yaz.', 'print("Başladı")\nprin("Hata")\nprint("Bitti")', hata=True, acikla='İlk satır çalışır; ikinci satırda <code>prin</code> tanınmaz: NameError.'),
  hesap('Yukarıdaki programda “Bitti” yazılır mı? (evet / hayır)', [('Cevap', 'hayır')], ['Yorumlayıcı hatalı satırda durur; sonraki satırlar çalışmaz.']),
  hesap('Python programlarının dosya uzantısı nedir? (noktasıyla yaz)', [('Uzantı', '.py')], ['Örnek: <code>merhaba.py</code>.']),
  hesap('IDLE’da programı çalıştıran klavye tuşu hangisidir?', [('Tuş', 'F5')], ['Run → Run Module (F5).'])]),
 seti('print', '2.2', 'print() soruları', 'Tırnak varsa yazı, yoksa hesap. Virgül araya boşluk koyar.', [
  cikti('Ekrana ne yazar?', 'print(4 + 6)'), cikti('Ekrana ne yazar?', 'print("4 + 6")', acikla='Tırnak içindeki olduğu gibi yazılır.'), cikti('Ekrana ne yazar?', 'print("4" + "6")', acikla='İki yazı yan yana eklenir.'),
  cikti('Ekrana ne yazar?', 'print("Toplam:", 4 + 6)', acikla='Virgül araya bir boşluk koyar.'), cikti('Ekrana ne yazar?', 'print("ab" * 3)', acikla='Yazı bir sayıyla çarpılınca tekrarlanır.'),
  cikti('Ekrana ne yazar?', 'print(9 / 3)', acikla='<code>/</code> her zaman ondalıklı sonuç verir.'), cikti('Ekrana ne yazar?', 'print("Yaş", 15, "Boy", 1.6)'),
  cikti('Hata türünü yaz.', 'Print("Merhaba")', hata=True, acikla='Python büyük/küçük harfi ayırır.'), cikti('Hata türünü yaz.', 'print("Yaşım " + 15)', hata=True, acikla='Yazı ile sayı <code>+</code> ile toplanamaz.'),
  cikti('Ekrana ne yazar?', 'print("-" * 5, "son")')]),
 seti('bicim', '2.3', 'Biçimlendirme soruları', '<code>\\n</code> alt satır, <code>\\t</code> sekme; <code>sep</code> araya, <code>end</code> sona konur.', [
  cikti('Ekrana ne yazar?', 'print("A\\nB")', acikla='<code>\\n</code> alt satıra geçirir.'), cikti('Ekrana ne yazar?', 'print("1", "2", "3", sep="-")'), cikti('Ekrana ne yazar?', 'print("1", "2", "3", sep="")'),
  cikti('Ekrana ne yazar?', 'print("Mer", end="")\nprint("haba")', acikla='<code>end=""</code> satırı bitirmez.'), cikti('Ekrana ne yazar?', 'print("a", end="-")\nprint("b", end="-")\nprint("c")'),
  cikti('Ekrana ne yazar?', '# print("Bir")\nprint("İki")', acikla='<code>#</code> ile başlayan satır çalışmaz.'), cikti('Ekrana ne yazar?', 'print(5)  # print(6)'), cikti('Ekrana ne yazar?', 'print("18", "12", "2026", sep="/")'),
  cikti('Ekrana ne yazar?', 'print("O \\"evet\\" dedi")', acikla='<code>\\"</code> yazının içine tırnak koyar.')]),
 seti('degisken', '2.4', 'Değişken soruları', 'Atama: sağdaki değer soldaki ada konur. Aynı ada yeni değer konursa eskisi silinir.', [
  cikti('Ekrana ne yazar?', 'a = 5\nb = 10\nc = a + b\nprint(c)'), cikti('Ekrana ne yazar?', 'x = 3\nx = 8\nprint(x)', acikla='Son atanan değer geçerlidir.'), cikti('Ekrana ne yazar?', 'x = 8\ny = x\nx = 20\nprint(y)', acikla='y’ye 8 kopyalandı; x sonradan değişti.'),
  cikti('Ekrana ne yazar?', 'sehir = "Bursa"\nprint("sehir")', acikla='Tırnak içindeki bir yazıdır, değişken değil.'), cikti('Ekrana ne yazar?', 'sehir = "Bursa"\nprint(sehir)'),
  cikti('Ekrana ne yazar?', 'a = 2\nb = 3\na = a + b\nb = a + b\nprint(a, b)', acikla='a = 5 olur; sonra b = 5 + 3 = 8.'), cikti('Ekrana ne yazar?', 'a = 3\nb = 9\ngecici = a\na = b\nb = gecici\nprint(a, b)', acikla='Takas: değerler yer değiştirir.'),
  cikti('Hata türünü yaz.', 'toplam = 5\nprint(Toplam)', hata=True, acikla='<code>toplam</code> ile <code>Toplam</code> ayrı adlardır.'),
  hesap('Hangisi geçerli bir değişken adıdır: <code>2not</code>, <code>not_2</code>, <code>not 2</code>?', [('Geçerli ad', 'not_2')], ['Sayıyla başlamaz, boşluk içermez.']), cikti('Ekrana ne yazar?', 'ad, yas = "Can", 14\nprint(yas, ad)')]),
 seti('tur', '2.5', 'Veri türü soruları', 'Tür adını Python’un yazdığı gibi gir: int, float, str ya da bool.', [
  hesap('<code>42</code> değerinin türü nedir?', [('Tür', 'int')], ['Tam sayı.']), hesap('<code>"42"</code> değerinin türü nedir?', [('Tür', 'str')], ['Tırnak içindeki her şey yazıdır.']), hesap('<code>4.2</code> değerinin türü nedir?', [('Tür', 'float')], ['Ondalıklı sayı.']),
  hesap('<code>7 &gt; 3</code> ifadesinin türü nedir?', [('Tür', 'bool')], ['Karşılaştırmanın sonucu True ya da False’tur.']), hesap('<code>10 / 2</code> işleminin sonucunun türü nedir?', [('Tür', 'float')], ['<code>/</code> her zaman float verir: 5.0.']),
  cikti('Ekrana ne yazar?', 'print("15" + "15")'), cikti('Ekrana ne yazar?', 'print(15 + 15)'), cikti('Ekrana ne yazar?', 'print("15" * 2)'), cikti('Ekrana ne yazar?', 'print(7 + 2.0)', acikla='İşleme bir float girerse sonuç float olur.'),
  cikti('Ekrana ne yazar?', 'yas = 15\nprint(yas >= 18)'), cikti('Hata türünü yaz.', 'print("15" + 15)', hata=True)]),
 seti('islec', '2.6', 'İşleç soruları', '<code>//</code> tam bölüm, <code>%</code> kalan, <code>**</code> üs. Öncelik: parantez, üs, çarpma-bölme, toplama-çıkarma.', [
  cikti('Ekrana ne yazar?', 'print(17 // 5)'), cikti('Ekrana ne yazar?', 'print(17 % 5)'), cikti('Ekrana ne yazar?', 'print(2 ** 5)'), cikti('Ekrana ne yazar?', 'print(20 / 4)'),
  cikti('Ekrana ne yazar?', 'print(2 + 3 * 4)'), cikti('Ekrana ne yazar?', 'print((2 + 3) * 4)'), cikti('Ekrana ne yazar?', 'print(10 - 4 // 2)', acikla='Önce tam bölme: 2; 10 − 2 = 8.'),
  cikti('Ekrana ne yazar?', 'a = 39\nb = a // 10\nc = a % 10\nprint(b, c)', acikla='Onlar ve birler basamağı ayrıldı.'), cikti('Ekrana ne yazar?', 'a = 39\nb = a // 10\nc = a % 10\nprint(c * 10 + b)', acikla='Basamaklar yer değiştirdi.'),
  cikti('Ekrana ne yazar?', 'dakika = 135\nprint(dakika // 60, dakika % 60)'), cikti('Ekrana ne yazar?', 'print(round(3.14159, 2))'), cikti('Ekrana ne yazar?', 'print(max(3, 8, 5) - min(3, 8, 5))'),
  cikti('Hata türünü yaz.', 'print(8 / 0)', hata=True)]),
 seti('girdi', '2.7', 'input ve tür dönüşümü soruları', 'Kullanıcının yazdıkları sorunun içinde verilir. <code>input()</code> her zaman yazı verir.', [
  hesap('Kullanıcı 7 ve 5 yazıyor: <code>a = input()</code>, <code>b = input()</code>, <code>print(a + b)</code>. Ekrana ne yazar?', [('Ekran', '75')], ['<code>input()</code> yazı verir; iki yazı yan yana eklenir.']),
  hesap('Kullanıcı 7 ve 5 yazıyor: <code>a = int(input())</code>, <code>b = int(input())</code>, <code>print(a + b)</code>. Ekrana ne yazar?', [('Ekran', '12')], ['<code>int()</code> ile sayıya çevrildi; toplama yapılır.']),
  cikti('Ekrana ne yazar?', 'print(int("12") + 3)'), cikti('Ekrana ne yazar?', 'print(float("2.5") * 2)'), cikti('Ekrana ne yazar?', 'print(str(12) + "3")'), cikti('Ekrana ne yazar?', 'print(int(7.9))', acikla='<code>int()</code> yuvarlamaz, virgülden sonrasını atar.'),
  cikti('Ekrana ne yazar?', 'print(round(7.9))'), cikti('Ekrana ne yazar?', 'yas = "15"\nprint(type(yas) == str)', acikla='Tırnak içindeki 15 bir yazıdır; karşılaştırma True verir.'),
  cikti('Hata türünü yaz.', 'print(int("3.5"))', hata=True, acikla='Ondalıklı yazı önce <code>float()</code> ile çevrilmelidir.'), cikti('Hata türünü yaz.', 'print(int("on"))', hata=True),
  hesap('Kullanıcı 4 yazıyor: <code>k = float(input())</code>, <code>print(k * k)</code>. Ekrana ne yazar?', [('Ekran', '16.0')], ['<code>float</code> ile çevrildiği için sonuç ondalıklıdır.'])]),
 seti('kisa', '2.8', 'Kısa atama ve f-string soruları', '<code>a += 3</code>, <code>a = a + 3</code> demektir. f-string’de süslü parantezin yerine değer gelir.', [
  cikti('Ekrana ne yazar?', 'a = 10\na += 5\nprint(a)'), cikti('Ekrana ne yazar?', 'a = 10\na -= 4\na *= 2\nprint(a)'), cikti('Ekrana ne yazar?', 'a = 10\na /= 4\nprint(a)'), cikti('Ekrana ne yazar?', 'a = 17\na //= 5\nprint(a)'), cikti('Ekrana ne yazar?', 'a = 17\na %= 5\nprint(a)'),
  cikti('Ekrana ne yazar?', 's = "Py"\ns += "thon"\nprint(s)'), cikti('Ekrana ne yazar?', 'ad = "Ece"\nprint(f"Selam {ad}!")'), cikti('Ekrana ne yazar?', 'ad = "Ece"\nprint("Selam {ad}!")', acikla='Baştaki <code>f</code> unutulmuş; süslü parantezler olduğu gibi yazılır.'),
  cikti('Ekrana ne yazar?', 'x = 3\ny = 4\nprint(f"{x} + {y} = {x + y}")'), cikti('Ekrana ne yazar?', 'ort = 78.666\nprint(f"{ort:.1f}")'), cikti('Ekrana ne yazar?', 'print("{} ve {}".format("A", "B"))'),
  cikti('Hata türünü yaz.', 'sayac += 1', hata=True, acikla='Değeri olmayan değişkene <code>+=</code> uygulanamaz.')]),
]

# ek ödevler: her derse üç ödev daha (derslerdeki üç ödevle birlikte altı)
EK = {
 '1.1': ['Bir ATM’den para çekmeyi en az 8 adımlı algoritma olarak yaz.', 'Saat ücreti ve çalışılan saati alıp kazancı yazan algoritmayı yaz; 120 ve 6 için izle.', 'Yanlış sıralanmış bir algoritma yaz ve arkadaşından düzeltmesini iste.'],
 '1.2': ['<code>50 - 3 ** 2 * 4 + 12 / 6</code> ifadesini adım adım çöz.', 'Parantez ekleyerek <code>2 + 3 * 4 - 1</code> ifadesinden 19, 11 ve 15 sonuçlarını elde et.', 'a = 7, b = 2 için altı karşılaştırma işaretinin her biriyle birer soru yaz ve cevapla.'],
 '1.3': ['Kenarları okunan dikdörtgenler prizmasının hacmini yazan akış şemasını çiz.', 'TL tutarını ve kuru okuyup dolar karşılığını yazan şemayı çiz.', 'Bir şemayı bilerek hatalı çiz (yanlış şekil, eksik ok); hataları listele.'],
 '1.4': ['Yaşı okuyup çocuk (0–12), genç (13–17), yetişkin (18+) yazan algoritmayı yaz ve 12, 13, 18 için izle.', 'Üç kenar okuyup üçgen oluşup oluşmadığını yazan algoritmayı yaz (iki kenarın toplamı üçüncüden büyük olmalı).', 'Bir yılın artık yıl olup olmadığını bulan algoritmayı araştır ve yaz.'],
 '1.5': ['1’den 100’e kadar 7’ye tam bölünen sayıları yazan algoritmayı yaz.', 'Kullanıcı 0 girene kadar sayı okuyup toplamını yazan algoritmayı yaz.', 'Beş sayı okuyup en büyüğünü bulan algoritmayı yaz ve (4, 9, 2, 9, 7) için izle.'],
 '2.1': ['Kurulu Python’da Shell’de <code>2 + 3</code> yaz; sonra aynı satırı bir dosyada çalıştır. Farkı not et.', 'Beş satırlık bir program yaz; üçüncü satıra hata koy ve kaç satırın çalıştığını gözle.', 'Derleyici ile yorumlayıcı arasındaki farkı araştır ve iki cümleyle yaz.'],
 '2.2': ['Kendi kartvizitini yazdır: çizgiler, ad, okul, e-posta.', 'Tırnak içinde ve dışında beşer işlem yazdır; çıktıları karşılaştır.', 'Yıldızlarla 5 satırlık bir üçgen yazdır (her satırda bir yıldız fazla).'],
 '2.3': ['Bir şiirin dört dizesini tek <code>print</code> ile alt alta yazdır.', 'Saati <code>sep</code> ile 14:35:07 biçiminde yazdır.', 'Bir programın her satırına ne yaptığını anlatan yorum ekle.'],
 '2.4': ['Bir filmin adını, yılını ve süresini değişkenlerde tutup yazdır.', 'Bir sabit tanımla (<code>KDV_ORANI = 20</code>) ve üç ürünün KDV’sini onunla hesapla.', 'Aynı programı anlamsız adlarla (a, b, c) ve anlamlı adlarla iki kez yaz; hangisinin okunaklı olduğunu açıkla.'],
 '2.5': ['Sınıfındaki bir arkadaşın için altı bilgi yaz ve her birinin türünü belirt.', '<code>True + True</code> yazdır; sonucu ve nedenini araştır.', 'Beş değer için önce türünü tahmin et, sonra <code>type()</code> ile kontrol et.'],
 '2.6': ['Bir sayının karesini, küpünü ve karekökünü (<code>** 0.5</code>) yazdır.', 'Üç basamaklı bir sayının basamakları toplamını <code>//</code> ve <code>%</code> ile bul.', 'Günlük 2,5 litre su içen birinin bir yılda içtiği suyu ve kaç damacana (19 L) ettiğini hesapla.'],
 '2.7': ['Kullanıcıdan iki sayı alıp dört işlemin sonucunu yazdır.', 'Doğum yılını alıp kaç gün yaşadığını yaklaşık olarak hesapla (yıl × 365).', 'Benzin fiyatını, aracın 100 km’de yaktığını ve yolun uzunluğunu alıp yakıt maliyetini yazdır.'],
 '2.8': ['Bir sayacı 0’dan başlatıp beş kez <code>+= 2</code> uygula; her adımı yazdır.', 'Kullanıcıdan ad, soyad ve yaş alıp f-string ile bir tanıtım cümlesi yazdır.', 'Üç ürünün adını ve fiyatını f-string hizalamasıyla tablo olarak yazdır; fiyatlar iki basamaklı olsun.'],
}

# ───────── Seviye 3–7 ─────────
def C(code, acikla='', inp=(), q='Bu program ekrana ne yazar?', hata=False):
    return cikti(q if not hata else 'Bu program hata verir. Hata türünü yaz.', code, inp=inp, acikla=acikla, hata=hata)
IF = 'x = %s\nif x > 10:\n    print("A")\nprint("B")'
A += [
 seti('if', '3.1', 'if', 'Koşul doğruysa girintili blok çalışır; girintisiz satır her zaman çalışır.', [
  C('x = 12\nif x > 10:\n    print("büyük")', 'Koşul doğru.'), C('x = 7\nif x > 10:\n    print("A")\nprint("B")', 'Koşul yanlış; yalnızca girintisiz satır çalışır.'),
  C('x = 15\nif x > 10:\n    print("A")\nprint("B")', 'İkisi de yazılır.'), C('x = 10\nif x > 10:\n    print("A")\nprint("B")', '10 > 10 yanlıştır.'),
  C('n = 8\nif n % 2 == 0:\n    print("çift")\nif n > 5:\n    print("büyük")', 'İki bağımsız if; ikisi de doğru.'),
  C('p = 40\nif p < 50:\n    print("kaldı")\n    print(50 - p)', 'Blokta iki satır var.'),
  C('a = 5\nif a = 5:\n    print("beş")', hata=True, acikla='Karşılaştırma == ile yapılır; tek eşittir yazım hatasıdır.'),
  C('a = 5\nif a == 5:\nprint("beş")', hata=True, acikla='Blok girintili olmalı: IndentationError.')]),
 seti('ifelse', '3.2', 'if-else', 'İki bloktan her zaman yalnızca biri çalışır.', [
  C('o = 62\nif o >= 50:\n    print("Geçti")\nelse:\n    print("Kaldı")'), C('o = 49.5\nif o >= 50:\n    print("Geçti")\nelse:\n    print("Kaldı")'),
  C('s = 7\nif s % 2 == 0:\n    print("çift")\nelse:\n    print("tek")', '7 % 2 = 1.'), C('a, b = 4, 9\nif a > b:\n    print(a)\nelse:\n    print(b)', 'Büyük olan yazılır.'),
  C('y = 18\nif y > 18:\n    print("yetişkin")\nelse:\n    print("değil")', 'Sınır değer: 18 > 18 yanlış.'),
  C('t = 650\nif t >= 500:\n    t = t * 0.9\nprint(t)', '650’nin %90’ı.'), C('p = "abc"\nif p == "ABC":\n    print("doğru")\nelse:\n    print("yanlış")', 'Büyük/küçük harf farklıdır.'),
  C('x = -4\nif x < 0:\n    x = -x\nprint(x)', 'Mutlak değer.')]),
 seti('mantik', '3.3', 'Mantıksal işleçler', 'and: ikisi de doğru olmalı. or: biri yeter. not: tersine çevirir.', [
  C('print(5 > 3 and 2 > 4)'), C('print(5 > 3 or 2 > 4)'), C('print(not 5 > 3)'), C('x = 15\nprint(x > 10 and x < 20)'), C('x = 25\nprint(10 <= x <= 20)'),
  C('print(7 != 7, 7 == 7.0)', '7 ile 7.0 eşit sayılır.'), C('print("elma" == "Elma")'), C('a, b = True, False\nprint(a and not b)'),
  C('y = 1900\nprint((y % 4 == 0 and y % 100 != 0) or y % 400 == 0)', '1900 yüze bölünür, 400’e bölünmez: artık yıl değil.'),
  C('print(2 + 3 > 4 and 10 / 2 == 5)', 'Önce aritmetik, sonra karşılaştırma, sonra and.')]),
 seti('elif', '3.4', 'if-elif-else', 'Koşullar yukarıdan aşağı sorulur; ilk doğru olanın bloğu çalışır.', [
  C('s = 25\nif s >= 100:\n    print("Gaz")\nelif s > 0:\n    print("Sıvı")\nelse:\n    print("Katı")'), C('s = 0\nif s >= 100:\n    print("Gaz")\nelif s > 0:\n    print("Sıvı")\nelse:\n    print("Katı")', '0 > 0 yanlıştır.'),
  C('o = 85\nif o >= 85:\n    print("Takdir")\nelif o >= 70:\n    print("Teşekkür")\nelse:\n    print("Geçti")'),
  C('o = 90\nif o >= 50:\n    print("Geçti")\nelif o >= 85:\n    print("Takdir")', 'İlk doğru koşulda durulur; sıra yanlış kurulmuş.'),
  C('o = 90\nif o >= 85:\n    print("Takdir")\nif o >= 70:\n    print("Teşekkür")', 'elif değil, iki bağımsız if: ikisi de çalışır.'),
  C('n = 0\nif n > 0:\n    print("pozitif")\nelif n < 0:\n    print("negatif")\nelse:\n    print("sıfır")'),
  C('p = 68\nif p >= 85:\n    h = "A"\nelif p >= 70:\n    h = "B"\nelif p >= 55:\n    h = "C"\nelse:\n    h = "F"\nprint(h)')]),
 seti('icice', '3.5', 'İç içe if', 'İçteki soru yalnızca dıştaki koşul doğruysa sorulur.', [
  C('y, e = 20, False\nif y >= 18:\n    if e:\n        print("kiralar")\n    else:\n        print("ehliyet yok")\nelse:\n    print("yaş tutmuyor")'),
  C('y, e = 16, True\nif y >= 18:\n    if e:\n        print("kiralar")\n    else:\n        print("ehliyet yok")\nelse:\n    print("yaş tutmuyor")', 'Dış koşul yanlış; ehliyete bakılmaz.'),
  C('s = 7\nif s > 0:\n    if s % 2 == 0:\n        print("pozitif çift")\n    else:\n        print("pozitif tek")'),
  C('a, b, c = 4, 9, 6\nif a >= b:\n    m = a if a >= c else c\nelse:\n    m = b if b >= c else c\nprint(m)', 'En büyük sayı.'),
  C('b, t = 1500, 400\nif t <= b:\n    if t % 50 == 0:\n        b -= t\nprint(b)'), C('b, t = 1500, 420\nif t <= b:\n    if t % 50 == 0:\n        b -= t\nprint(b)', '420, 50’nin katı değil; bakiye değişmez.'),
  C('v, f = 70, 45\nif f >= 50:\n    print("ortalamaya bakılır")\nelse:\n    print("bütünleme")')]),
 seti('harf', '3.6', 'Girdi temizleme', 'lower() küçültür, upper() büyütür, strip() baştaki ve sondaki boşlukları atar.', [
  C('print("PyThOn".lower())'), C('print("python".upper())'), C('print("  evet ".strip() == "evet")'), C('c = " EVET "\nprint(c.strip().lower() == "evet")'),
  C('c = "Evet"\nif c == "evet":\n    print("devam")\nelse:\n    print("dur")', 'Temizlenmeden karşılaştırıldı.'),
  C('s = "t"\nif s.upper() == "T":\n    print("toplama")'), C('print(len("  ab  ".strip()))'),
  C('p = "python2026"\nif len(p) < 8:\n    print("zayıf")\nelif len(p) < 12:\n    print("orta")\nelse:\n    print("güçlü")', '10 karakter.')]),
 seti('while', '4.1', 'while', 'Başlangıç, koşul, değişim: üçünü bul ve tur tur izle.', [
  C('i = 0\nwhile i < 3:\n    i += 1\nprint(i)'), C('i = 1\nwhile i <= 4:\n    print(i, end=" ")\n    i += 1'), C('i = 5\nwhile i > 0:\n    i -= 2\nprint(i)', '5 → 3 → 1 → −1.'),
  C('k = 2\nwhile k < 20:\n    k *= 2\nprint(k)', '2, 4, 8, 16, 32.'), C('x = 3\nt = 0\nwhile x < 10:\n    x += 3\n    t += 1\nprint(t)', 'Üç tur.'),
  C('b = 0\nh = 0\nwhile b < 100:\n    b += 15\n    h += 1\nprint(h, b)', '7 haftada 105.'), C('n = 10\nwhile n < 5:\n    n += 1\nprint(n)', 'Koşul baştan yanlış; döngü hiç çalışmaz.')]),
 seti('toplam', '4.2', 'Toplam ve sayma', 'Biriktiren değişken döngüden önce başlar, içinde artar.', [
  C('i = 1\nt = 0\nwhile i <= 5:\n    t += i\n    i += 1\nprint(t)'), C('i = 1\nc = 1\nwhile i <= 4:\n    c *= i\n    i += 1\nprint(c)', '4 faktöriyel.'),
  C('i = 1\nt = 0\nwhile i <= 10:\n    if i % 2 == 0:\n        t += i\n    i += 1\nprint(t)', '2 + 4 + 6 + 8 + 10.'),
  C('i = 0\ns = 0\nwhile i < 6:\n    if i % 3 == 0:\n        s += 1\n    i += 1\nprint(s)', '0 ve 3.'),
  C('n = 472\nt = 0\nwhile n > 0:\n    t += n % 10\n    n //= 10\nprint(t)', 'Rakamlar toplamı.'),
  C('i = 0\nwhile i < 3:\n    t = 0\n    t += 5\n    i += 1\nprint(t)', 'Toplam döngü içinde sıfırlanıyor: hep 5.'),
  hesap('Notlar 70, 40, 55, 90, 30; geçme notu 60. Geçen ve kalan sayısı kaçtır?', [('Geçen', 2), ('Kalan', 3)], ['60 ve üzeri: 70 ve 90.'])]),
 seti('for', '4.3', 'for ve range', 'range(a, b, c): a’dan başla, b’ye gelince dur, c’şer ilerle. Bitiş dâhil değil.', [
  C('for i in range(4):\n    print(i, end=" ")'), C('for i in range(2, 6):\n    print(i, end=" ")'), C('for i in range(1, 10, 3):\n    print(i, end=" ")'), C('for i in range(10, 0, -4):\n    print(i, end=" ")'),
  C('t = 0\nfor i in range(1, 6):\n    t += i\nprint(t)'), C('print(len(range(3, 12)))', '12 − 3 = 9 sayı.'), C('t = 0\nfor i in range(1, 11):\n    if i % 2 == 1:\n        t += i\nprint(t)', '1 + 3 + 5 + 7 + 9.'),
  C('for h in "abc":\n    print(h.upper(), end="")'), C('c = 1\nfor i in range(1, 6):\n    c *= i\nprint(c)')]),
 seti('break', '4.4', 'break ve continue', 'break döngüyü bitirir; continue yalnızca o turu atlar.', [
  C('for i in range(1, 10):\n    if i == 4:\n        break\n    print(i, end=" ")'), C('for i in range(1, 7):\n    if i == 4:\n        continue\n    print(i, end=" ")'),
  C('for i in range(1, 10):\n    if i % 3 == 0:\n        continue\n    print(i, end=" ")'), C('for s in range(50, 100):\n    if s % 13 == 0:\n        print(s)\n        break', '52 = 13 × 4.'),
  C('i = 0\nwhile True:\n    i += 2\n    if i > 7:\n        break\nprint(i)'), C('t = 0\nfor i in range(10):\n    if i % 2 == 0:\n        continue\n    if i > 6:\n        break\n    t += i\nprint(t)', '1 + 3 + 5.'),
  C('h = 3\nwhile h > 0:\n    h -= 1\n    if h == 1:\n        break\nprint(h)')]),
 seti('icdongu', '4.5', 'İç içe döngü', 'Dıştaki her turda içteki baştan sona döner; tur sayıları çarpılır.', [
  C('s = 0\nfor i in range(3):\n    for j in range(4):\n        s += 1\nprint(s)'), C('for i in range(2):\n    for j in range(3):\n        print("*", end="")\n    print()'),
  C('for i in range(1, 4):\n    print("*" * i)'), C('s = 0\nfor a in range(1, 7):\n    for b in range(1, 7):\n        if a + b == 7:\n            s += 1\nprint(s)', 'İki zarda toplam 7: altı durum.'),
  C('for i in range(1, 4):\n    for j in range(1, i + 1):\n        print(j, end="")\n    print()'), C('t = 0\nfor i in range(1, 4):\n    for j in range(1, 3):\n        t += i * j\nprint(t)', '(1+2+3) × (1+2) = 18.'),
  C('s = 0\nfor i in range(5):\n    for j in range(5):\n        if j > i:\n            break\n        s += 1\nprint(s)', '1 + 2 + 3 + 4 + 5.')]),
 seti('oyun', '4.6', 'Tahmin oyunu', 'Karar ve döngüyü birlikte izle.', [
  hesap('1–100 arasında her seferinde ortayı söylersen bir sayıyı en çok kaç denemede bulursun?', [('Deneme', 7)], ['100 → 50 → 25 → 13 → 7 → 4 → 2 → 1: yedi yarılama.']),
  hesap('Gizli sayı 37. Tahminler sırayla 50, 25, 37. İkinci tahminden sonra verilen ipucu nedir? (daha büyük / daha küçük)', [('İpucu', 'daha büyük')], ['25 < 37.']),
  C('g = 37\nd = 0\nfor t in [50, 25, 37, 40]:\n    d += 1\n    if t == g:\n        break\nprint(d)', 'Üçüncü tahminde bulunur ve döngü biter.'),
  C('g = 64\nhak = 5\nfor t in [50, 75, 62]:\n    hak -= 1\nprint(hak * 20)', 'Kalan iki hak, 40 puan.'),
  C('g = 37\nfor t in [150, 50]:\n    if t < 1 or t > 100:\n        print("geçersiz")\n        continue\n    print("küçük" if t > g else "büyük")'),
  C('d = 0\nfor a in range(1, 6):\n    if a * 3 + a + 4 == 4 * a + 4:\n        d += 1\nprint(d)', 'Eşitlik her a için doğrudur.')]),
 seti('indeks', '5.1', 'İndeks ve dilim', 'İndeks 0’dan başlar; dilimde bitiş dâhil değildir.', [
  C('print("Python"[0], "Python"[-1])'), C('print("Bilgisayar"[3:6])'), C('print("merhaba"[:3])'), C('print("merhaba"[4:])'), C('print("Python"[::-1])'), C('print("abcdef"[::2])'),
  C('print(len("Ankara") - 1)', 'Son indeks.'), C('print("ar" in "Ankara", "AR" in "Ankara")'), C('k = "kalem"\nprint("h" + k[1:])'), C('print("abc"[5])', hata=True, acikla='Sınır dışı indeks: IndexError.')]),
 seti('metot', '5.2', 'Yazı metotları', 'Metotlar yeni yazı verir; asıl yazı değişmez.', [
  C('print("ali can".title())'), C('print("elma armut elma".count("elma"))'), C('print("elma armut".find("armut"))'), C('print("elma".find("x"))'),
  C('print("a-b-c".split("-"))'), C('print(len("bir iki üç dört".split()))'), C('print("12a".isdigit(), "123".isdigit())'), C('print("bir iki".replace(" ", "_"))'),
  C('m = "ali"\nm.upper()\nprint(m)', 'Sonuç bir yere konmadı; m değişmedi.'), C('print("-".join(["a", "b", "c"]))')]),
 seti('liste', '5.3', 'Liste', 'Liste değiştirilebilir; append sona ekler, pop çıkarır.', [
  C('a = [3, 6, 9]\na.append(12)\nprint(a)'), C('a = [3, 6, 9]\na[1] = 0\nprint(a)'), C('a = [1, 2, 3]\na.insert(0, 9)\nprint(a)'), C('a = [1, 2, 3, 2]\na.remove(2)\nprint(a)', 'İlk 2 silinir.'),
  C('a = [5, 6, 7]\nx = a.pop()\nprint(x, a)'), C('a = [4, 8, 15, 16]\nprint(a[1:3], a[-1])'), C('print(len([[1, 2], [3]]))', 'İki eleman var; ikisi de liste.'), C('a = [1, 2]\nprint(a + [3], a * 2)'),
  C('a = [1, 2]\nprint(a[2])', hata=True, acikla='Son indeks 1: IndexError.')]),
 seti('lmetot', '5.4', 'Liste metotları', 'sort yerinde sıralar; sorted yeni liste verir.', [
  C('n = [70, 45, 90]\nprint(sum(n), max(n), min(n))'), C('n = [3, 1, 2]\nn.sort()\nprint(n)'), C('n = [3, 1, 2]\nprint(sorted(n), n)'), C('n = [3, 1, 2]\nn.sort(reverse=True)\nprint(n[0])'),
  C('a = [1, 2]\nb = a\nb.append(3)\nprint(a)', 'b = a kopya değildir.'), C('a = [1, 2]\nb = a.copy()\nb.append(3)\nprint(a)'), C('a = [1]\na.extend([2, 3])\nprint(len(a))'), C('a = [1]\na.append([2, 3])\nprint(len(a))', 'Liste tek eleman olarak eklenir.'),
  C('o = ["A", "B", "A"]\nprint(o.count("A"), o.index("B"))'), C('n = [8, 9, 6, 10, 7]\nn.remove(max(n))\nn.remove(min(n))\nprint(sum(n) / len(n))')]),
 seti('ldongu', '5.5', 'Listede döngü', 'Değer için for x in liste; değiştirmek için indeks.', [
  C('t = 0\nfor n in [70, 45, 90]:\n    if n >= 50:\n        t += 1\nprint(t)'), C('y = []\nfor s in [3, 4, 7, 10]:\n    if s % 2 == 0:\n        y.append(s * s)\nprint(y)'),
  C('a = [2, 4, 6]\nfor x in a:\n    x = x * 10\nprint(a)', 'x kopyadır; liste değişmez.'), C('a = [2, 4, 6]\nfor i in range(len(a)):\n    a[i] *= 10\nprint(a)'),
  C('for i, ad in enumerate(["Ali", "Ece"], 1):\n    print(i, ad)'), C('s = [["Ali", 70], ["Ece", 95]]\nprint(s[1][0], s[0][1])'), C('k = ["su", "limonata", "çay"]\nu = ""\nfor x in k:\n    if len(x) > len(u):\n        u = x\nprint(u)'),
  C('print([x * 2 for x in [1, 2, 3]])', 'Liste üreteci: her elemanın iki katı.')]),
 seti('demet', '5.6', 'Demet', 'Demet değiştirilemez; açma ile değişkenlere dağıtılır.', [
  C('d = (3, 7)\nx, y = d\nprint(x + y)'), C('a, b = 5, 9\na, b = b, a\nprint(a, b)'), C('print(type((5,)) == tuple, type((5)) == tuple)'), C('g = ("Pzt", "Sal", "Çar")\nprint(g[-1], len(g))'),
  C('d = (1, 2)\nd[0] = 5', hata=True, acikla='Demet değiştirilemez: TypeError.'), C('for ad, p in [("Ali", 70), ("Ece", 95)]:\n    print(ad, p)'), C('l = list((1, 2))\nl.append(3)\nprint(tuple(l))'),
  C('a = ("O", "Ş", "M")\nprint(a[2 - 1])')]),
 seti('sozluk', '5.7', 'Sözlük', 'Değere anahtarla ulaşılır; get anahtar yoksa hata vermez.', [
  C('d = {"a": 1}\nd["b"] = 2\nd["a"] = 5\nprint(d)'), C('f = {"elma": 30}\nprint(f.get("muz", 0))'), C('f = {"elma": 30}\nprint(f["muz"])', hata=True, acikla='Olmayan anahtar: KeyError.'),
  C('f = {"elma": 30, "muz": 80}\nprint(sum(f.values()), len(f))'), C('f = {"elma": 30, "muz": 80}\nprint("muz" in f, 80 in f)', 'in anahtarlara bakar.'),
  C('s = {}\nfor h in "anana":\n    s[h] = s.get(h, 0) + 1\nprint(s)'), C('f = {"a": 1, "b": 2}\ndel f["a"]\nprint(list(f.keys()))'), C('o = {"ad": "Ali", "notlar": [70, 80]}\nprint(o["notlar"][1])'),
  C('f = {"elma": 30, "muz": 80}\nfor u, t in f.items():\n    if t > 50:\n        print(u)')]),
 seti('def', '6.1', 'Fonksiyon tanımlama', 'def tanımlar; gövdeyi çağrı çalıştırır.', [
  C('def f():\n    print("A")\nprint("B")', 'Fonksiyon çağrılmadı.'), C('def f():\n    print("A")\nf()\nf()'), C('def a():\n    print(1)\ndef b():\n    a()\n    print(2)\nb()'),
  C('f()\ndef f():\n    print("A")', hata=True, acikla='Tanımdan önce çağrıldı: NameError.'), C('def c():\n    print("-" * 5)\nc()\nprint("x")\nc()'),
  C('def say():\n    for i in range(3):\n        print(i, end="")\nsay()'), hesap('Bir fonksiyon 3 satır yazdırıyor ve 4 kez çağrılıyor. Ekrana kaç satır yazılır?', [('Satır', 12)], ['3 × 4.'])]),
 seti('param', '6.2', 'Parametreler', 'Argümanlar parametrelere sırayla eşleşir; verilmeyen için varsayılan kullanılır.', [
  C('def s(ad):\n    print("Merhaba", ad)\ns("Ece")'), C('def f(a, b=5):\n    print(a + b)\nf(2)'), C('def f(a, b=5):\n    print(a + b)\nf(2, 1)'), C('def f(a, b):\n    print(a - b)\nf(b=10, a=3)'),
  C('def c(u=3, k="*"):\n    print(k * u)\nc(k="=")'), C('def f(a, b):\n    print(a, b)\nf(1)', hata=True, acikla='Eksik argüman: TypeError.'), C('def k(n):\n    for i in range(n):\n        print("#" * n)\nk(2)'),
  C('def us(t, k=2):\n    print(t ** k)\nus(5)\nus(2, 3)')]),
 seti('return', '6.3', 'return', 'return değeri geri verir ve fonksiyonu bitirir; return yoksa None döner.', [
  C('def k(x):\n    return x * x\nprint(k(3) + k(4))'), C('def f(x):\n    print(x * 2)\ny = f(4)\nprint(y)', 'Önce 8 yazılır; y ise None’dır.'), C('def c(s):\n    return s % 2 == 0\nprint(c(12), c(7))'),
  C('def b(a, b):\n    if b == 0:\n        return "Tanımsız"\n    return a / b\nprint(b(5, 0))'), C('def i(l):\n    return min(l), max(l)\nk, b = i([4, 9, 2])\nprint(b - k)'),
  C('def f(n):\n    c = 1\n    for i in range(1, n + 1):\n        c *= i\n    return c\nprint(f(5))'), C('def f():\n    return 1\n    return 2\nprint(f())', 'İlk return fonksiyonu bitirir.'),
  C('def kdv(f, o=20):\n    return f * (1 + o / 100)\nprint(kdv(100), kdv(100, 10))')]),
 seti('kapsam', '6.4', 'Etki alanı', 'Fonksiyon içinde atanan ad yereldir; dışarıdaki değişmez.', [
  C('x = 5\ndef f():\n    x = 8\n    return x * 2\nprint(f(), x)'), C('p = 10\ndef d():\n    p = 99\nd()\nprint(p)'), C('s = 0\ndef a():\n    global s\n    s += 1\na()\na()\nprint(s)'),
  C('def h():\n    gizli = 42\nh()\nprint(gizli)', hata=True, acikla='Yerel değişken dışarıdan görülmez: NameError.'), C('s = 0\ndef a():\n    s += 1\na()', hata=True, acikla='global yazılmadan atama: UnboundLocalError.'),
  C('def e(l):\n    l.append(9)\nn = [1]\ne(n)\nprint(n)', 'Liste gönderilince asıl liste değişir.'), C('G = 50\ndef g(p):\n    return p >= G\nprint(g(49), g(50))'), C('def a(d):\n    return d + 1\ns = 0\ns = a(a(s))\nprint(s)')]),
 seti('gomulu', '6.5', 'Gömülü fonksiyonlar', 'abs, round, divmod, min, max, sorted, zip, any, all.', [
  C('print(abs(-7), pow(2, 5))'), C('print(divmod(17, 5))'), C('print(round(3.14159, 2))'), C('print(bool(0), bool("a"), bool([]))'), C('print(max(["su", "limonata"], key=len))'),
  C('print(dict(zip(["a", "b"], [1, 2])))'), C('n = [70, 45, 90]\nprint(all(x >= 50 for x in n), any(x >= 85 for x in n))'), C('print(sorted([3, 1, 2], reverse=True))'),
  C('d, s = divmod(135, 60)\nprint(d, s)'), C('print(int("42") + 1, str(4) + "2")')]),
 seti('modul', '6.6', 'math ve random', 'Modül import edilir; fonksiyonları modül adıyla çağrılır.', [
  C('import math\nprint(math.sqrt(144))'), C('import math\nprint(math.floor(7.9), math.ceil(7.1))'), C('import math\nprint(math.factorial(4))'), C('from math import sqrt\nprint(sqrt(9) + 1)'),
  C('import math as m\nprint(round(m.pi, 2))'), C('print(math.sqrt(4))', hata=True, acikla='Modül import edilmedi: NameError.'), C('import math\nprint(math.sqrt(3 ** 2 + 4 ** 2))', 'Hipotenüs.'),
  hesap('<code>random.randint(1, 6)</code> kaç farklı sayı üretebilir?', [('Adet', 6)], ['1, 2, 3, 4, 5, 6: iki uç da dâhil.']),
  hesap('<code>random.choice(["taş", "kâğıt", "makas"])</code> için “taş” gelme olasılığı kaçta kaçtır? (1/3 biçiminde yaz)', [('Olasılık', '1/3')], ['Üç seçenekten biri.'])]),
 seti('kendi', '6.7', 'Modül ve docstring', 'Docstring fonksiyonun ilk satırına üçlü tırnakla yazılır.', [
  C('def f():\n    """Selam verir."""\n    return 1\nprint(f.__doc__)'), C('from datetime import date\nprint((date(2026, 1, 10) - date(2026, 1, 1)).days)'), C('from datetime import date\nprint(date(2026, 12, 18).strftime("%d.%m.%Y"))'),
  C('from datetime import date\nd = date(2026, 12, 18)\nprint(d.year, d.month)'), C('G = 50\ndef o(a, b):\n    return (a + b) / 2\nprint("geçti" if o(30, 80) >= G else "kaldı")'),
  hesap('<code>geometri.py</code> modülündeki <code>alan</code> fonksiyonu <code>import geometri as g</code> yazıldıktan sonra nasıl çağrılır?', [('Çağrı', 'g.alan()')], ['Takma ad, nokta, fonksiyon adı.']),
  hesap('Kendi dosyana hangi adı verirsen <code>import random</code> bozulur?', [('Dosya adı', 'random.py')], ['Python önce senin dosyanı bulur.'])]),
 seti('hata', '6.8', 'Hata yakalama', 'Hata olursa except, olmazsa else, her durumda finally çalışır.', [
  C('try:\n    print(int("12") + 1)\nexcept ValueError:\n    print("hata")'), C('try:\n    print(int("on"))\nexcept ValueError:\n    print("hata")'), C('try:\n    print(10 / 0)\nexcept ZeroDivisionError:\n    print("sıfır")\nfinally:\n    print("bitti")'),
  C('try:\n    x = 5\nexcept ValueError:\n    print("A")\nelse:\n    print("B")\nfinally:\n    print("C")'), C('int("abc")', hata=True, acikla='ValueError.'), C('print("5" + 3)', hata=True, acikla='Yazı ile sayı toplanamaz: TypeError.'),
  C('print(10 / 0)', hata=True, acikla='ZeroDivisionError.'), C('try:\n    print([1, 2][5])\nexcept IndexError:\n    print("sınır dışı")'),
  C('def b(a, c):\n    try:\n        return a / c\n    except ZeroDivisionError:\n        return 0\nprint(b(8, 2), b(8, 0))')]),
 seti('dosya', '7.1', 'Dosya işlemleri', '“w” siler ve yazar, “a” ekler, “r” okur.', [
  C('with open("a.txt", "w") as d:\n    d.write("bir\\niki\\n")\nwith open("a.txt") as d:\n    print(len(d.readlines()))'),
  C('with open("a.txt", "w") as d:\n    d.write("x")\nwith open("a.txt", "w") as d:\n    d.write("y")\nwith open("a.txt") as d:\n    print(d.read())', 'İkinci “w” ilkini sildi.'),
  C('with open("a.txt", "w") as d:\n    d.write("x")\nwith open("a.txt", "a") as d:\n    d.write("y")\nwith open("a.txt") as d:\n    print(d.read())'),
  C('with open("a.txt", "w") as d:\n    d.write("Ali;70\\nEce;90\\n")\nt = 0\nwith open("a.txt") as d:\n    for s in d:\n        t += int(s.strip().split(";")[1])\nprint(t)'),
  C('open("yok.txt")', hata=True, acikla='FileNotFoundError.'), C('with open("a.txt", "w") as d:\n    d.write(70)', hata=True, acikla='Dosyaya yalnızca yazı yazılır: TypeError.'),
  C('with open("a.txt", "w") as d:\n    d.write("bir\\niki\\n")\nwith open("a.txt") as d:\n    print(d.readline().strip())')]),
 seti('json', '7.2', 'JSON', 'dumps/loads yazıyla, dump/load dosyayla çalışır.', [
  C('import json\nprint(json.dumps({"a": 1}))'), C('import json\nprint(json.loads("[1, 2, 3]")[1])'), C('import json\nprint(type(json.dumps([1])) == str)'), C('import json\nprint(json.dumps({"ok": True, "x": None}))', 'true ve null olarak yazılır.'),
  C('import json\nprint(json.loads(json.dumps((1, 2))))', 'Demet listeye dönüşür.'), C('import json\nwith open("v.json", "w") as d:\n    json.dump({"n": [70, 80]}, d)\nwith open("v.json") as d:\n    print(sum(json.load(d)["n"]))'),
  C('import json\nprint(json.dumps({1: "a"}))', 'Anahtar yazıya dönüşür.'), C('import json\ntry:\n    json.loads("{bozuk}")\nexcept json.JSONDecodeError:\n    print("geçersiz")')]),
 seti('sinif', '7.3', 'Sınıf ve nesne', 'Nitelik nesnenin bildiği, metot yaptığıdır.', [
  C('class K:\n    def __init__(self, ad):\n        self.ad = ad\nk = K("Pamuk")\nprint(k.ad)'), C('class S:\n    def __init__(self):\n        self.d = 0\n    def artir(self):\n        self.d += 1\ns = S()\ns.artir()\ns.artir()\nprint(s.d)'),
  C('class D:\n    def __init__(self, e, b):\n        self.e, self.b = e, b\n    def alan(self):\n        return self.e * self.b\nprint(D(4, 5).alan())'),
  C('class H:\n    def __init__(self, b=0):\n        self.b = b\na = H(100)\nc = H()\na.b -= 30\nprint(a.b, c.b)', 'Her nesnenin kendi bakiyesi var.'),
  C('class K:\n    def ses():\n        print("miyav")\nK().ses()', hata=True, acikla='Metotta self unutulmuş: TypeError.'),
  C('class U:\n    def __init__(self, f, s):\n        self.f, self.s = f, s\nl = [U(15, 10), U(60, 4)]\nprint(sum(u.f * u.s for u in l))')]),
 seti('turtle', '7.4', 'Turtle', 'Düzgün çokgende dönüş açısı = 360 / kenar sayısı.', [
  hesap('Eşkenar üçgen çizerken her köşede kaç derece dönülür?', [('Açı', 120)], ['360 / 3.']), hesap('Düzgün sekizgen için dönüş açısı kaçtır?', [('Açı', 45)], ['360 / 8.']),
  hesap('<code>for i in range(5): forward(100); right(144)</code> hangi şekli çizer? (kare / yıldız / beşgen)', [('Şekil', 'yıldız')], ['5 × 144 = 720: iki tam tur, beş köşeli yıldız.']),
  hesap('Bir kareyi 12 kez, her seferinde eşit açıyla döndürerek tam tur atan desen için her seferinde kaç derece dönülür?', [('Açı', 30)], ['360 / 12.']),
  hesap('İç içe iki döngü: dış 10, iç 4 tur; içte bir <code>forward</code> var. Kaplumbağa kaç çizgi çizer?', [('Çizgi', 40)], ['10 × 4.']),
  hesap('Kalemi kaldırmadan <code>goto(100, 0)</code> yapılırsa ne olur? (çizgi çizer / çizmez)', [('Sonuç', 'çizgi çizer')], ['İz bırakmamak için önce penup() gerekir.'])]),
 seti('proje1', '7.5', 'Not sistemi ve kod denetimi', 'Sınır değerleri dene.', [
  C('def d(o):\n    if o >= 85:\n        return "Takdir"\n    if o >= 70:\n        return "Teşekkür"\n    if o >= 50:\n        return "Geçti"\n    return "Kaldı"\nprint(d(84.9), d(50))'),
  C('def o(n):\n    return sum(n) / len(n) if n else 0\nprint(o([]), o([50, 100]))'), C('def d(o):\n    if o > 50:\n        return "Geçti"\n    return "Kaldı"\nprint(d(50))', 'Hatalı kod: > yerine >= olmalıydı.'),
  C('def o(n):\n    return sum(n) / len(n)\nprint(o([]))', hata=True, acikla='Boş liste: ZeroDivisionError.'), C('print(all(0 <= n <= 100 for n in [50, 120]))'),
  C('s = [{"ad": "Ali", "n": [70, 90]}, {"ad": "Ece", "n": [40, 50]}]\no = [sum(x["n"]) / 2 for x in s]\nprint(s[o.index(max(o))]["ad"])'),
  hesap('Yapay zekânın yazdığı kodu kullanmadan önceki ilk adım nedir? (oku / sil / paylaş)', [('Adım', 'oku')], ['Anlamadığın kodu kullanma: önce oku, sonra test et.'])]),
 seti('proje2', '7.6', 'Rehber, Git ve README', 'Çekirdek fonksiyonlar değer döndürür.', [
  C('r = {}\ndef e(ad):\n    ad = ad.strip().title()\n    if ad in r:\n        return False\n    r[ad] = 1\n    return True\nprint(e("ali kaya"), e(" Ali Kaya "))'),
  C('r = {"Ali Kaya": 1, "Ece Kara": 2, "Can Su": 3}\nprint([a for a in r if "ka" in a.lower()])'), C('r = {"Ali": 1}\nprint(r.pop("Ali", None) is not None, r.pop("Yok", None) is not None)'),
  C('t = "0555 111 22 33"\nx = t.replace(" ", "")\nprint(x.isdigit() and len(x) == 11)'), C('t = "12345"\nx = t.replace(" ", "")\nprint(x.isdigit() and len(x) == 11)'),
  hesap('Dosyaların o anki hâlini açıklamayla kaydeden Git komutu hangisidir? (init / commit / push)', [('Komut', 'commit')], ['git commit -m "açıklama".']),
  hesap('Git’in takip etmemesi gereken dosyalar hangi dosyaya yazılır?', [('Dosya', '.gitignore')], ['Kişisel veri ve geçici dosyalar buraya yazılır.'])]),
]
EK.update({
 '3.1': ['Bir sayı alıp 100’den büyükse “Üç basamaklı ya da daha büyük” yazdır.', 'Yaş 13’ten küçükse “Bu site için veli izni gerekir” yazdır.', 'Girinti hatası olan üç satırlık bir kod yaz, hatayı oku ve düzelt.'],
 '3.2': ['İki sayı alıp birincinin ikinciye tam bölünüp bölünmediğini yazdır.', 'Bir karakter alıp rakam olup olmadığını (<code>"0" &lt;= k &lt;= "9"</code>) söyle.', 'Maaş 30000 ve altıysa %20, üstüyse %10 zam uygula; yeni maaşı yazdır.'],
 '3.3': ['Bir sayının 1–100 aralığında ve çift olup olmadığını tek koşulla denetle.', 'Yaş ve gelir bilgisine göre burs hakkı: yaş 25’ten küçük ve gelir 20000’in altında.', 'Altı karşılaştırma işlecinin her biriyle birer örnek yaz ve sonuçlarını tahmin et.'],
 '3.4': ['Ay numarasına göre o ayın kaç gün çektiğini yazdır (şubat 28).', 'Deprem büyüklüğüne göre dört kademeli sınıflandırma yap.', 'İnternet paketi: kullanılan GB’ye göre üç tarifeden ücret hesapla.'],
 '3.5': ['Kütüphane: üye mi, üyeyse gecikmiş kitabı var mı? Her durum için mesaj ver.', 'Üç sayıyı küçükten büyüğe sıralı yazdır (sort kullanmadan).', 'Bir koordinatın (x, y) hangi bölgede olduğunu ya da eksen üzerinde olduğunu bul.'],
 '3.6': ['Kullanıcıdan şehir adı al; hangi harflerle yazılırsa yazılsın “Ankara” ise “Başkent” yazdır.', 'Evet/hayır sorusunda e, evet, E, EVET cevaplarının hepsini kabul et.', 'Üç soruluk kişilik testi yaz; cevaplara göre üç sonuçtan birini göster.'],
 '4.1': ['100’den geriye yedişer say; negatif olunca dur.', 'Bir sayının kaç basamaklı olduğunu <code>// 10</code> ile döngüde bul.', 'Kullanıcı “dur” yazana kadar yazdığını tekrar eden “yankı” programı yaz.'],
 '4.2': ['1’den n’ye kadar tek sayıların toplamını bul (n kullanıcıdan).', 'On sayı alıp pozitif, negatif ve sıfır adetlerini say.', 'Girilen notların en yükseği ile en düşüğü arasındaki farkı bul.'],
 '4.3': ['1’den 20’ye kadar sayıların karelerinin toplamını bul.', 'Bir sayının bölenlerini ve bölen sayısını yazdır.', 'Fibonacci dizisinin ilk 15 terimini yazdır.'],
 '4.4': ['Kullanıcı doğru cevabı verene kadar aynı matematik sorusunu sor; deneme sayısını yaz.', '1–100 arasında hem 6’ya hem 8’e bölünen ilk sayıyı bul.', 'Bir cümledeki sesli harfleri atlayarak yazdır (continue ile).'],
 '4.5': ['Sayılardan oluşan dik üçgen yazdır (1 / 22 / 333 / 4444).', 'Satranç tahtası deseni yazdır (8 × 8, # ve boşluk).', 'İki zar atıldığında her toplamın (2–12) kaç farklı şekilde geldiğini say.'],
 '4.6': ['Tahmin oyununa zorluk seviyesi ekle: kolay 10 hak, orta 7, zor 5.', 'Oyunun sonunda bütün tahminleri sırayla göster (ipucu: bir yazıya ekle).', 'Kendi oyununu tasarla: kurallarını algoritma olarak yaz, sonra kodla.'],
 '5.1': ['Bir kelimenin ortadaki harfini (tek sayıda harf varsa) yazdır.', 'Bir cümleyi tersten ve kelimeleri tersten olmak üzere iki biçimde yazdır.', 'Bir yazıda büyük harf sayısını bul.'],
 '5.2': ['Bir cümledeki her kelimenin ilk harfini büyüt (title kullanmadan, split ve döngüyle).', 'E-posta adresi geçerli mi: içinde bir “@” ve ondan sonra bir nokta var mı?', 'Sansür: yasaklı bir kelimeyi yıldızlarla değiştir.'],
 '5.3': ['Kullanıcıdan alınan 5 sayıdan çift olanları ayrı bir listeye koy.', 'Bir listenin ilk ve son elemanının yerini değiştir.', 'Müzik çalma listesi: şarkı ekle, sıradakini çal (pop(0)), listeyi göster.'],
 '5.4': ['Bir not listesini büyükten küçüğe sıralayıp ilk üçü yazdır.', 'İki listede ortak olan elemanları bul.', 'Bir listedeki tekrar eden elemanları temizleyerek yeni liste oluştur.'],
 '5.5': ['Bir sayı listesinin elemanlarını ters sırada, yeni bir listeye döngüyle aktar.', 'Ad ve not listelerinden kalan öğrencilerin adlarını listele.', 'İç içe listeyle 3 × 3 bir tablo oluştur ve satır toplamlarını yazdır.'],
 '5.6': ['Bir noktanın (x, y) orijine uzaklığını hesapla; noktayı demet olarak tut.', '(ad, yaş) demetlerini yaşa göre sıralı yazdır.', 'Dört mevsimi ve her mevsimin aylarını iç içe demetle tut; yazdır.'],
 '5.7': ['Başkentler sözlüğü: ülke sor, başkentini söyle; yoksa eklemeyi öner.', 'Bir sınıfın not sözlüğünde en yüksek notu alan öğrenciyi bul.', 'Alışveriş sepeti: ürün–adet sözlüğü ve fiyat sözlüğünden toplam tutarı hesapla.'],
 '6.1': ['Üç satırlık bir ASCII resmi çizen fonksiyon yaz ve dört kez çağır.', 'Bir programın başlığını, gövdesini ve kapanışını üç fonksiyona ayır.', 'Birbirini çağıran üç fonksiyon yaz; çıktının sırasını önce kâğıtta tahmin et.'],
 '6.2': ['Adı ve yaşı alıp “… yıl sonra 100 yaşında olacaksın” yazdıran fonksiyon yaz.', 'Bir listeyi ve bir sayıyı alıp o sayıdan büyük elemanları yazdıran fonksiyon yaz.', 'Varsayılan para birimi “TL” olan <code>fiyat_yaz(tutar, birim="TL")</code> yaz.'],
 '6.3': ['Bir yılın artık yıl olup olmadığını döndüren fonksiyon yaz.', 'Bir listenin en büyük ikinci elemanını döndüren fonksiyon yaz.', 'Bir yazının palindrom olup olmadığını döndüren fonksiyon yaz ve beş kelimeyle dene.'],
 '6.4': ['İçinde üç yerel değişken olan bir fonksiyon yaz; her birine dışarıdan ulaşmayı dene.', 'Global sayaç kullanan bir oyunu parametre ve return ile yeniden yaz.', 'Bir listeyi parametre alıp değiştiren ve değiştirmeyen iki fonksiyon yaz; farkı göster.'],
 '6.5': ['Bir sayı listesinin mutlak değerlerinin toplamını bul.', 'Üç listeyi (ad, yaş, şehir) <code>zip</code> ile gezip tablo yazdır.', 'Saniyeyi gün, saat, dakika, saniyeye çeviren fonksiyon yaz (<code>divmod</code>).'],
 '6.6': ['İki nokta arasındaki uzaklığı <code>math.sqrt</code> ile hesapla.', 'Zar atışı benzetimi: 600 atışta her yüzün kaç kez geldiğini say.', 'Sınıf listesinden rastgele ikişerli gruplar oluştur.'],
 '6.7': ['Yeni yıla kaç gün kaldığını hesapla (kendi bilgisayarında).', '<code>araclar.py</code> modülü yaz: en az dört yardımcı fonksiyon, her birinde docstring.', 'Eski bir programındaki sihirli sayıları sabitlere çevir.'],
 '6.8': ['Bir sözlükten değer okuyan programda <code>KeyError</code> yakala.', 'Listeden indeksle eleman silen programda geçersiz indeksi ele al.', 'Geçerli bir e-posta girilene kadar soran fonksiyon yaz.'],
 '7.1': ['Bir dosyadaki sayıların toplamını ve ortalamasını bul.', 'Bir metin dosyasını satır numaralarıyla başka bir dosyaya kopyala.', 'Günlük programı: her çalıştırmada tarihi ve yazılan notu dosyaya ekle.'],
 '7.2': ['Sözlük uygulaması: kelime–anlam çiftlerini JSON’da sakla; ekle ve ara.', 'Bir JSON dosyasındaki kayıtları bir alana göre sıralayıp yeniden kaydet.', 'Oyun kaydı: oyuncu adı, seviye ve puanı kaydet; açılışta kaldığı yerden devam ettir.'],
 '7.3': ['<code>Daire</code> sınıfı: yarıçap; alan ve çevre metotları.', '<code>Termometre</code> sınıfı: santigrat tutar; Fahrenhayt ve Kelvin döndüren metotlar.', '<code>Kutuphane</code> sınıfı: kitap ekle, ödünç ver, iade al, listele.'],
 '7.4': ['İç içe üç kare çiz (küçükten büyüğe).', 'Gökkuşağı: yedi renkte yedi yarım çember.', 'Kullanıcının girdiği kenar sayısı ve tekrar sayısıyla desen çizen program yaz.'],
 '7.5': ['Programa “ada göre ara” seçeneğini ekle.', 'Her öğrencinin notlarını çubuk grafik (█) olarak gösteren bir seçenek ekle.', 'Programın bir bölümünü yapay zekâya yazdır; kendi yazdığınla karşılaştırıp üç fark bul.'],
 '7.6': ['Rehbere grup (aile, okul, diğer) alanı ekle ve gruba göre listele.', 'Rehberi adın yerine telefona göre arayan bir seçenek ekle.', 'Projen için altı maddelik final kontrol listesini doldur ve eksikleri tamamla.'],
})
