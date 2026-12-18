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
