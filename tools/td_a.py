# -*- coding: utf-8 -*-
from kit import *
from kit import _kutu, _cozum_kutu

GIRIS = 'Eksik kodu tamamla; hatalı programda hatalı satırı bul ve doğrusunu yaz.'
BAS = 'Tamamla ve düzelt'


def H(q, alanlar, adimlar):
    """elle çözülen soru; alanlar = [(etiket, [kabul edilen yazımlar]), …]"""
    return {'q': q, 'f': [[e, [str(x) for x in v]] for e, v in alanlar], 's': list(adimlar)}


def gduzelt(q, code, satir, dogru, inp=(), acikla=''):
    """girinti hatası: dogru satır girintisiyle birlikte verilir (kit.duzelt girintiyi korur, burada değiştiririz)"""
    code = code.strip('\n'); L = code.split('\n'); assert 1 <= satir <= len(L)
    D = list(L); D[satir - 1] = dogru; tam = '\n'.join(D)
    o1, e1 = run(code, inp); o2, e2 = run(tam, inp)
    assert not e2, ('düzeltilmiş kod hata verdi', tam, o2); assert e1 or o1 != o2, ('hatalı kod zaten doğru çalışıyor', code)
    numarali = '\n'.join('%2d  %s' % (i + 1, l) for i, l in enumerate(L))
    return {'q': q + _kutu(numarali, 'Python — hatalı program (satır numaralı)', 'alg'), 'f': [['Hatalı satır no', [str(satir)]]],
            's': ([acikla] if acikla else []) + [_cozum_kutu(tam, inp)]}


def S(num, sorular):
    assert len(sorular) == 4
    return seti('td' + num.replace('.', '-'), num, BAS, GIRIS, sorular)


TD = [
 # ───────── Seviye 1: algoritma (Python yok) ─────────
 S('1.1', [
  H('Bu algoritma bir karenin alanını ekrana yazmalı. 3. adım boş kalmış; oraya ne yazmalısın?' +
    alg('1. Başla\n2. Kenarı al (kenar)\n3. ............\n4. alan değerini ekrana yaz\n5. Bitir'),
    [('3. adım', ['alan = kenar * kenar', 'alan = kenar ** 2', 'alan = kenar x kenar'])],
    ['Alanı yazmadan önce hesaplamalısın: alan = kenar * kenar. Kenar 4 ise ekrana 16 yazılır.']),
  H('Bu algoritma üç sayının ortalamasını bulmalı. 4. adımdaki boşluğa hangi sayı gelmeli?' +
    alg('1. Başla\n2. a, b ve c sayılarını al\n3. toplam = a + b + c\n4. ort = toplam / ....\n5. ort değerini ekrana yaz\n6. Bitir'),
    [('Boşluk', ['3'])],
    ['Ortalama, toplamın sayı adedine bölümüdür. Üç sayı olduğu için toplam / 3.']),
  H('Bu algoritma dikdörtgenin alanını yazmalı ama kenarlar 3 ve 5 iken ekrana 8 yazıyor. Hangi adım hatalı, doğrusu ne?' +
    alg('1. Başla\n2. Kısa kenarı al (kenar1)\n3. Uzun kenarı al (kenar2)\n4. alan = kenar1 + kenar2\n5. alan değerini ekrana yaz\n6. Bitir'),
    [('Hatalı adım no', ['4']), ('Adımın doğrusu', ['alan = kenar1 * kenar2', 'alan = kenar2 * kenar1'])],
    ['Alan kenarların toplamı değil çarpımıdır: alan = kenar1 * kenar2. 3 ve 5 için 15 yazılır.']),
  H('Bu algoritma bir sayının karesini yazmalı ama a = 6 için ekrana 12 yazıyor. Hangi adım hatalı, doğrusu ne?' +
    alg('1. Başla\n2. Sayıyı al (a)\n3. kare = a * 2\n4. kare değerini ekrana yaz\n5. Bitir'),
    [('Hatalı adım no', ['3']), ('Adımın doğrusu', ['kare = a * a', 'kare = a ** 2'])],
    ['Kare, sayının kendisiyle çarpımıdır: kare = a * a. a = 6 için 36 yazılır.'])]),
 S('1.2', [
  H('Bu hesabın sonucu 15 çıkmalı. Boşluğa hangi işlem işareti gelmeli?' + alg('sonuc = 20 - 8 .... 3'),
    [('İşaret', ['+'])],
    ['Toplama ve çıkarma aynı öncelikte, soldan sağa yapılır: 20 − 8 = 12, 12 + 3 = 15.']),
  H('Bu hesabın sonucu 9 çıkmalı. Boşluğa hangi sayı gelmeli?' + alg('sonuc = 2 ** .... + 1'),
    [('Sayı', ['3'])],
    ['Önce üs yapılır: 2 ** 3 = 8; sonra 8 + 1 = 9.']),
  H('Bu algoritma iki notun ortalamasını bulmalı ama 60 ve 80 için 100 yazıyor. Hangi adım hatalı, doğrusu ne?' +
    alg('1. Başla\n2. not1, not2 oku\n3. ortalama = not1 + not2 / 2\n4. ortalama yaz\n5. Bitir'),
    [('Hatalı adım no', ['3']), ('Adımın doğrusu', ['ortalama = (not1 + not2) / 2'])],
    ['Bölme toplamadan önce yapıldığı için yalnız not2 ikiye bölündü. Toplamı parantez içine al: (60 + 80) / 2 = 70.']),
  H('Bir öğrenci işlemi adım adım çözmüş ama bir satırda öncelik kuralını çiğnemiş. Hangi satır hatalı, doğrusu ne?' +
    alg('1.  20 + 16 / 4 - 10 * 1 + 5\n2.  36 / 4 - 10 * 1 + 5\n3.  9 - 10 + 5\n4.  4', 'Hatalı çözüm'),
    [('Hatalı satır no', ['2']), ('Satırın doğrusu', ['20 + 4 - 10 + 5', '20 + 4 - 10 * 1 + 5'])],
    ['Önce bölme ve çarpma yapılır: 16 / 4 = 4, 10 * 1 = 10. Doğru satır 20 + 4 − 10 + 5; sonuç 19.'])]),
 S('1.3', [
  H('Akış şemasında her adımın bir şekli var. 4. adımın şekli boş kalmış; hangi şekil olmalı? (oval / paralelkenar / dikdörtgen / eşkenar dörtgen)' +
    alg('1. (oval)          Başla\n2. (paralelkenar)  c oku\n3. (dikdörtgen)    f = c * 9 / 5 + 32\n4. (..........)    f yaz\n5. (oval)          Bitir'),
    [('Şekil', ['paralelkenar'])],
    ['Ekrana yazma bir çıkış adımıdır; giriş ve çıkış adımları paralelkenara yazılır.']),
  H('Bu şema santigrat dereceyi fahrenhayta çeviriyor. c = 10 girilince ekrana 50 yazması için boşluğa hangi sayı gelmeli?' +
    flow([('s', 'Başla'), ('io', 'c oku'), ('p', 'f = c * 9 / 5 + ....'), ('io', 'f yaz'), ('e', 'Bitir')]),
    [('Sayı', ['32'])],
    ['10 * 9 = 90, 90 / 5 = 18. 50’ye ulaşmak için 18 + 32 gerekir.']),
  H('Bu şemanın adımlarından biri yanlış şekle yazılmış. Hangi adım hatalı, doğru şekli ne?' +
    alg('1. (oval)          Başla\n2. (paralelkenar)  kenar1, kenar2 oku\n3. (paralelkenar)  alan = kenar1 * kenar2\n4. (paralelkenar)  alan yaz\n5. (oval)          Bitir'),
    [('Hatalı adım no', ['3']), ('Doğru şekil', ['dikdörtgen'])],
    ['Hesap yapılan adım bir işlem adımıdır; işlemler dikdörtgene yazılır.']),
  H('Bu şema dikdörtgenin çevresini yazmalı ama kenarlar 3 ve 5 iken 11 yazıyor. Hangi adım hatalı, doğrusu ne?' +
    alg('1. (oval)          Başla\n2. (paralelkenar)  kenar1, kenar2 oku\n3. (dikdörtgen)    cevre = 2 * kenar1 + kenar2\n4. (paralelkenar)  cevre yaz\n5. (oval)          Bitir'),
    [('Hatalı adım no', ['3']), ('Adımın doğrusu', ['cevre = 2 * (kenar1 + kenar2)', 'cevre = (kenar1 + kenar2) * 2'])],
    ['Çarpma önce yapıldığı için yalnız kenar1 ikiyle çarpıldı. Doğrusu 2 * (kenar1 + kenar2) = 2 * 8 = 16.'])]),
 S('1.4', [
  H('Bu algoritmada ortalaması 50 olan öğrenci de geçmeli. Boşluğa hangi karşılaştırma işareti gelmeli?' +
    alg('1. Başla\n2. ort oku\n3. ort .... 50 ise "Geçtiniz" yaz\n4. değilse "Kaldınız" yaz\n5. Bitir'),
    [('İşaret', ['>=', '≥'])],
    ['“50 ve üstü” demek için &gt;= kullanılır; 50 &gt;= 50 doğrudur.']),
  H('Bu algoritma iki sayıdan büyük olanı ekrana yazmalı. Boşluğa ne gelmeli?' +
    alg('1. Başla\n2. sayi1, sayi2 oku\n3. sayi1 > sayi2 ise ...... yaz\n4. değilse sayi2 yaz\n5. Bitir'),
    [('Boşluk', ['sayi1'])],
    ['sayi1 &gt; sayi2 sorusunun cevabı Evet ise büyük olan sayi1’dir.']),
  H('Bu algoritma 18 yaşındakine de “Oy kullanabilir” yazmalı ama yas = 18 için “Henüz değil” yazıyor. Hangi adım hatalı, doğrusu ne?' +
    alg('1. Başla\n2. yas oku\n3. yas > 18 ise "Oy kullanabilir" yaz\n4. değilse "Henüz değil" yaz\n5. Bitir'),
    [('Hatalı adım no', ['3']), ('Adımın doğrusu', ['yas >= 18 ise "Oy kullanabilir" yaz', 'yas >= 18'])],
    ['Sınır değer: 18 &gt; 18 yanlıştır. “18 ve üstü” için yas &gt;= 18 yazılmalı.']),
  H('Bu algoritma sayının pozitif, negatif ya da sıfır olduğunu yazmalı ama sayi = −4 için “Sıfır” yazıyor. Hangi adım hatalı, doğrusu ne?' +
    alg('1. Başla\n2. sayi oku\n3. sayi > 0 ise "Pozitif" yaz\n4. değilse: sayi > 0 ise "Negatif" yaz\n5.         değilse "Sıfır" yaz\n6. Bitir'),
    [('Hatalı adım no', ['4']), ('Adımın doğrusu', ['değilse: sayi < 0 ise "Negatif" yaz', 'sayi < 0'])],
    ['İkinci soru ilkinin aynısı olmuş; negatif sayıyı yakalamak için sayi &lt; 0 sorulmalı.'])]),
 S('1.5', [
  H('Bu algoritma 1’den 10’a kadar sayıları ekrana yazmalı. Boşluğa hangi sayı gelmeli?' +
    alg('1. Başla\n2. sayac = 1\n3. sayac <= .... olduğu sürece:\n4.     sayac yaz\n5.     sayac = sayac + 1\n6. Bitir'),
    [('Sayı', ['10'])],
    ['sayac 10 olduğunda 10 &lt;= 10 doğrudur, 10 yazılır; 11 olunca döngü biter.']),
  H('Bu algoritma 1’den 10’a kadar sayıların toplamını (55) yazmalı. 4. adımdaki boşluğa ne gelmeli?' +
    alg('1. Başla\n2. sayac = 1, toplam = 0\n3. sayac <= 10 olduğu sürece:\n4.     toplam = toplam + ......\n5.     sayac = sayac + 1\n6. toplam yaz\n7. Bitir'),
    [('Boşluk', ['sayac'])],
    ['Her turda o anki sayac değeri toplama eklenir: 1 + 2 + … + 10 = 55.']),
  H('Bu algoritma 1’den 10’a kadar sayıları yazmalı ama son yazdığı sayı 9. Hangi adım hatalı, doğrusu ne?' +
    alg('1. Başla\n2. sayac = 1\n3. sayac < 10 olduğu sürece:\n4.     sayac yaz\n5.     sayac = sayac + 1\n6. Bitir'),
    [('Hatalı adım no', ['3']), ('Adımın doğrusu', ['sayac <= 10 olduğu sürece:', 'sayac <= 10', 'sayac < 11 olduğu sürece:', 'sayac < 11'])],
    ['10 &lt; 10 yanlış olduğu için 10 yazılmadan döngü biter. sayac &lt;= 10 yazılmalı.']),
  H('Bu algoritma 1’den 5’e kadar sayıların toplamını (15) yazmalı ama 9 yazıyor. Hangi adım hatalı, doğrusu ne?' +
    alg('1. Başla\n2. sayac = 1, toplam = 0\n3. sayac <= 5 olduğu sürece:\n4.     toplam = toplam + sayac\n5.     sayac = sayac + 2\n6. toplam yaz\n7. Bitir'),
    [('Hatalı adım no', ['5']), ('Adımın doğrusu', ['sayac = sayac + 1'])],
    ['Sayaç ikişer arttığı için yalnız 1, 3 ve 5 toplandı (9). Birer artmalı: sayac = sayac + 1.'])]),

 # ───────── Seviye 2 ─────────
 S('2.1', [
  tamamla('Program ekrana “Merhaba Sınıf!” yazsın. Boşluğa hangi komut gelmeli?',
          '____("Merhaba Sınıf!")', [['print']], acikla='Ekrana yazdıran komut print’tir.', beklenen='Merhaba Sınıf!'),
  tamamla('Program alt alta “Birinci satır” ve “İkinci satır” yazsın. Boşluğu tamamla.',
          'print("Birinci satır")\nprint(____)', [['"İkinci satır"', "'İkinci satır'"]],
          acikla='Yazı tırnak içinde verilir; her print yeni bir satıra yazar.', beklenen='Birinci satır\nİkinci satır'),
  duzelt('Program üç satır yazmalı ama ikinci satırda duruyor. Hatalı satırı bul ve düzelt.',
         'print("Bir")\nprin("İki")\nprint("Üç")', 2, ['print("İki")', "print('İki')"],
         acikla='Komutun adı yanlış yazılmış (NameError). Yorumlayıcı hatalı satırda durur, sonrasını çalıştırmaz.'),
  duzelt('Program “Başladı” ve “Bitti” yazmalı ama hiç çalışmıyor. Hatalı satırı bul ve düzelt.',
         'print("Başladı")\nprint("Bitti"', 2, ['print("Bitti")', "print('Bitti')"],
         acikla='Kapanış parantezi eksik: SyntaxError. Açılan her parantez kapanmalı.')]),
 S('2.2', [
  tamamla('Program ekrana “Toplam: 13” yazsın. Boşluğa hangi işaret gelmeli?',
          'print("Toplam:", 8 ____ 5)', [['+']], acikla='Tırnak dışındaki 8 + 5 hesaplanır; virgül araya boşluk koyar.', beklenen='Toplam: 13'),
  tamamla('Program ekrana 10 tane tire (----------) yazsın. Boşluğa hangi işaret gelmeli?',
          'print("-" ____ 10)', [['*']], acikla='Yazı bir sayıyla çarpılınca o kadar tekrarlanır.', beklenen='----------'),
  duzelt('Program “Yaşım 15” yazmalı ama hata veriyor. Hatalı satırı bul ve düzelt.',
         'print("Merhaba")\nprint("Yaşım " + 15)', 2, ['print("Yaşım", 15)', 'print("Yaşım " + "15")', 'print("Yaşım 15")'],
         acikla='Yazı ile sayı + ile birleştirilemez (TypeError). Virgülle ayır ya da 15’i de tırnak içine al.'),
  duzelt('Program 3 ile 4’ün çarpımını (12) yazmalı ama “3 * 4” yazıyor. Hatalı satırı bul ve düzelt.',
         'print("Çarpım:")\nprint("3 * 4")', 2, ['print(3 * 4)'],
         acikla='Tırnak içindeki her şey olduğu gibi yazılır. Hesap için tırnakları kaldır.')]),
 S('2.3', [
  tamamla('Program tarihi “18/12/2026” biçiminde yazsın. Boşluğu tamamla.',
          'print("18", "12", "2026", sep=____)', [['"/"', "'/'"]], acikla='sep, değerlerin arasına konacak yazıdır.', beklenen='18/12/2026'),
  tamamla('İki print tek satıra “Merhaba” yazsın. Boşluğu tamamla.',
          'print("Mer", end=____)\nprint("haba")', [['""', "''"]], acikla='end="" verilince print satırı bitirmez; sonraki yazı yanına eklenir.', beklenen='Merhaba'),
  duzelt('Program “Pazartesi” ve “Salı”yı alt alta yazmalı ama tek satıra yazıyor. Hatalı satırı bul ve düzelt.',
         'print("Günler:")\nprint("Pazartesi/nSalı")', 2, ['print("Pazartesi\\nSalı")', "print('Pazartesi\\nSalı')"],
         acikla='Alt satır işareti ters bölüyle yazılır: \\n. Düz bölü (/n) sıradan bir yazıdır.'),
  duzelt('Program “Merhaba!” yazmalı ama çalışmıyor. Hatalı satırı bul ve düzelt.',
         'Bu program selam verir\nprint("Merhaba!")', 1, ['# Bu program selam verir'],
         acikla='Açıklama satırı # ile başlamalı; yoksa Python onu kod sanar ve SyntaxError verir.')]),
 S('2.4', [
  tamamla('Program iki sayının toplamını (12) yazsın. Boşluğu tamamla.',
          'a = 7\nb = 5\ntoplam = ____\nprint(toplam)', [['a + b', 'b + a']], acikla='Sağdaki hesap yapılır, sonuç toplam kutusuna konur.', beklenen='12'),
  tamamla('Program a ile b’nin değerlerini takas edip “9 3” yazsın. Boşluğu tamamla.',
          'a = 3\nb = 9\ngecici = a\na = b\nb = ____\nprint(a, b)', [['gecici']], acikla='a’nın eski değeri gecici’de saklanmıştı; b’ye onu ver.', beklenen='9 3'),
  duzelt('Program “Merhaba Ece” yazmalı ama hata veriyor. Hatalı satırı bul ve düzelt.',
         'ad = "Ece"\nprint("Merhaba", Ad)', 2, ['print("Merhaba", ad)'],
         acikla='Python büyük/küçük harfi ayırır: ad ile Ad farklı adlardır (NameError).'),
  duzelt('Program “Şehir: Bursa” yazmalı ama “Şehir: sehir” yazıyor. Hatalı satırı bul ve düzelt.',
         'sehir = "Bursa"\nprint("Şehir:", "sehir")', 2, ['print("Şehir:", sehir)'],
         acikla='Tırnak içindeki sehir bir yazıdır; değişkenin değeri için tırnaksız yazılmalı.')]),
 S('2.5', [
  tamamla('Program ekrana “1515” yazsın. Boşluğu tamamla.',
          'print(____ + "15")', [['"15"', "'15'"]], acikla='İki yazı + ile yan yana eklenir; sayı olsaydı TypeError alırdın.', beklenen='1515'),
  tamamla('Program x’in türünü yazsın: <code>&lt;class \'bool\'&gt;</code>. Boşluğa hangi fonksiyon gelmeli?',
          'x = 7 > 3\nprint(____(x))', [['type']], acikla='type() bir değerin türünü verir; karşılaştırmanın sonucu bool’dur.', beklenen="<class 'bool'>"),
  duzelt('Program 15 ile 15’in toplamını (30) yazmalı ama hata veriyor. Hatalı satırı bul ve düzelt.',
         'print("Sonuç:")\nprint("15" + 15)', 2, ['print(15 + 15)'],
         acikla='"15" bir yazıdır (str); sayıyla toplanamaz. Tırnakları kaldır.'),
  duzelt('Program 3.14’ün iki katını (6.28) yazmalı ama garip bir sonuç yazıyor. Hatalı satırı bul ve düzelt.',
         'pi = 3,14\nprint(pi * 2)', 1, ['pi = 3.14'],
         acikla='Python’da ondalık ayıracı noktadır. Virgül iki ayrı değer oluşturur.')]),
 S('2.6', [
  tamamla('135 dakika kaç tam saat eder? Program “2 saat” yazsın. Boşluğa hangi işleç gelmeli?',
          'dakika = 135\nprint(dakika ____ 60, "saat")', [['//']], acikla='// tam bölümü verir: 135 // 60 = 2.', beklenen='2 saat'),
  tamamla('Program 47’nin birler basamağını (7) yazsın. Boşluğa hangi işleç gelmeli?',
          'sayi = 47\nprint(sayi ____ 10)', [['%']], acikla='% kalanı verir: 47’nin 10’a bölümünden kalan 7’dir.', beklenen='7'),
  duzelt('Program iki notun ortalamasını (70.0) yazmalı ama 100.0 yazıyor. Hatalı satırı bul ve düzelt.',
         'n1 = 60\nn2 = 80\nort = n1 + n2 / 2\nprint(ort)', 3, ['ort = (n1 + n2) / 2'],
         acikla='Bölme toplamadan önce yapılır; toplamı parantez içine almalısın.'),
  duzelt('Program kenarı 6 olan karenin alanını (36) yazmalı ama 4 yazıyor. Hatalı satırı bul ve düzelt.',
         'kenar = 6\nalan = kenar ^ 2\nprint(alan)', 2, ['alan = kenar ** 2', 'alan = kenar * kenar'],
         acikla='Python’da üs işleci ** dir; ^ başka bir işlemdir.')]),
 S('2.7', [
  tamamla('Kullanıcı 7 ve 5 yazıyor; program toplamı (12) yazsın. Boşluğa ne gelmeli?',
          'a = ____(input("Bir sayı: "))\nb = int(input("Bir sayı daha: "))\nprint(a + b)', [['int']], inp=['7', '5'],
          acikla='input() her zaman yazı verir; toplama için int() ile sayıya çevir.', beklenen='Bir sayı: 7\nBir sayı daha: 5\n12'),
  tamamla('Kullanıcı adını yazınca program “Merhaba Ece” yazsın. Boşluğa hangi komut gelmeli?',
          'ad = ____("Adın: ")\nprint("Merhaba", ad)', [['input']], inp=['Ece'],
          acikla='Kullanıcıdan bilgi input() ile alınır.', beklenen='Adın: Ece\nMerhaba Ece'),
  duzelt('Program kullanıcının gelecek yılki yaşını yazmalı ama hata veriyor. Hatalı satırı bul ve düzelt.',
         'yas = input("Yaşın: ")\nprint(yas + 1)', 1, ['yas = int(input("Yaşın: "))'], inp=['15'],
         acikla='input() yazı verir; yazıya 1 eklenemez (TypeError). int() ile sayıya çevir.'),
  duzelt('Kullanıcı fiyatı 2.5 yazıyor; program 3 adedin tutarını (7.5) yazmalı ama hata veriyor. Hatalı satırı bul ve düzelt.',
         'fiyat = int(input("Fiyat: "))\nprint(fiyat * 3)', 1, ['fiyat = float(input("Fiyat: "))'], inp=['2.5'],
         acikla='"2.5" ondalıklı bir yazıdır; int() çeviremez (ValueError). float() kullan.')]),
 S('2.8', [
  tamamla('Program puanı 5 artırıp 15 yazsın. Boşluğa hangi kısa atama işleci gelmeli?',
          'puan = 10\npuan ____ 5\nprint(puan)', [['+=']], acikla='puan += 5, puan = puan + 5 demektir.', beklenen='15'),
  tamamla('Program “Merhaba Ece!” yazsın. Boşluğa ne gelmeli?',
          'ad = "Ece"\nprint(____"Merhaba {ad}!")', [['f']], acikla='Yazının önüne f konunca süslü parantezin yerine değişkenin değeri gelir.', beklenen='Merhaba Ece!'),
  duzelt('Program “Can 14 yaşında” yazmalı ama süslü parantezleri olduğu gibi yazıyor. Hatalı satırı bul ve düzelt.',
         'ad = "Can"\nyas = 14\nprint("{ad} {yas} yaşında")', 3, ['print(f"{ad} {yas} yaşında")', "print(f'{ad} {yas} yaşında')"],
         acikla='Baştaki f unutulmuş; f olmadan süslü parantezler sıradan yazıdır.'),
  duzelt('Program 100 TL’den 30 TL harcayınca kalan bakiyeyi (70) yazmalı ama −30 yazıyor. Hatalı satırı bul ve düzelt.',
         'bakiye = 100\nbakiye =- 30\nprint(bakiye)', 2, ['bakiye -= 30', 'bakiye = bakiye - 30'],
         acikla='=- yazınca bakiyeye −30 atanır. Kısa atama işlecinde işaret eşittirden önce gelir: -=.')]),

 # ───────── Seviye 3 ─────────
 S('3.1', [
  tamamla('x 10’dan büyükse program “büyük” yazsın. Boşluğa hangi anahtar kelime gelmeli?',
          'x = 12\n____ x > 10:\n    print("büyük")', [['if']], acikla='Koşul if ile sorulur.', beklenen='büyük'),
  tamamla('Puan 50’nin altındaysa program “Kaldın” yazsın. Boşluğa hangi karşılaştırma işareti gelmeli?',
          'puan = 40\nif puan ____ 50:\n    print("Kaldın")', [['<']], acikla='“Altında” küçüktür demektir: puan &lt; 50.', beklenen='Kaldın'),
  duzelt('Program x 10’dan büyükse “büyük” yazmalı ama çalışmıyor. Hatalı satırı bul ve düzelt.',
         'x = 15\nif x > 10\n    print("büyük")', 2, ['if x > 10:'],
         acikla='if satırının sonunda iki nokta (:) olmalı; yoksa SyntaxError alırsın.'),
  duzelt('Program a 5’e eşitse “beş” yazmalı ama çalışmıyor. Hatalı satırı bul ve düzelt.',
         'a = 5\nif a = 5:\n    print("beş")', 2, ['if a == 5:'],
         acikla='Karşılaştırma == ile yapılır; tek = atamadır.')]),
 S('3.2', [
  tamamla('Sayı çift değilse program “tek” yazsın. Boşluğa hangi anahtar kelime gelmeli?',
          's = 7\nif s % 2 == 0:\n    print("çift")\n____:\n    print("tek")', [['else']], acikla='Koşul yanlışsa çalışacak blok else ile başlar.', beklenen='tek'),
  tamamla('50 ve üstü alan geçsin; not 50 iken program “Geçti” yazsın. Boşluğa hangi işaret gelmeli?',
          'o = 50\nif o ____ 50:\n    print("Geçti")\nelse:\n    print("Kaldı")', [['>=']], acikla='50’yi de kapsamak için &gt;= kullanılır.', beklenen='Geçti'),
  gduzelt('Program not 30 iken “Kaldı” yazmalı ama girinti hatası veriyor. Hatalı satırın numarasını yaz; çözümde doğru girintiyi gör.',
          'o = 30\nif o >= 50:\n    print("Geçti")\nelse:\nprint("Kaldı")', 5, '    print("Kaldı")',
          acikla='else bloğundaki satır 4 boşluk içeride olmalı (IndentationError).'),
  duzelt('Program iki sayıdan büyük olanı (9) yazmalı ama 4 yazıyor. Hatalı satırı bul ve düzelt.',
         'a = 9\nb = 4\nif a > b:\n    print(b)\nelse:\n    print(b)', 4, ['print(a)'],
         acikla='a &gt; b doğruysa büyük olan a’dır; o blokta a yazılmalı.')]),
 S('3.3', [
  tamamla('Yaş hem 13’ten büyük ya da eşit hem 19’dan küçük ya da eşitse program “Genç” yazsın. Boşluğa hangi işleç gelmeli?',
          'yas = 15\nif yas >= 13 ____ yas <= 19:\n    print("Genç")', [['and']], acikla='“Hem … hem …” için and kullanılır; iki koşul da doğru olmalı.', beklenen='Genç'),
  tamamla('Program “5 &gt; 3” ifadesinin tersini (False) yazsın. Boşluğa hangi işleç gelmeli?',
          'print(____ 5 > 3)', [['not']], acikla='not, doğruyu yanlışa, yanlışı doğruya çevirir.', beklenen='False'),
  duzelt('Program x 10 ile 20 arasındaysa “arada” yazmalı ama çalışmıyor. Hatalı satırı bul ve düzelt.',
         'x = 15\nif x >= 10 and <= 20:\n    print("arada")', 2, ['if x >= 10 and x <= 20:', 'if 10 <= x <= 20:', 'if 10 <= x and x <= 20:'],
         acikla='and’in iki yanı da tam bir karşılaştırma olmalı: x &gt;= 10 and x &lt;= 20.'),
  duzelt('Gün Cumartesi ya da Pazar ise program “Tatil” yazmalı ama Pazar için “Okul” yazıyor. Hatalı satırı bul ve düzelt.',
         'gun = "Pazar"\nif gun == "Cumartesi" and gun == "Pazar":\n    print("Tatil")\nelse:\n    print("Okul")', 2,
         ['if gun == "Cumartesi" or gun == "Pazar":', 'if gun == "Pazar" or gun == "Cumartesi":'],
         acikla='Bir gün aynı anda iki gün olamaz; and hep yanlış verir. “Biri yeter” için or kullanılır.')]),
 S('3.4', [
  tamamla('Sıcaklık 25 iken program “Sıvı” yazsın. Boşluğa hangi anahtar kelime gelmeli?',
          's = 25\nif s >= 100:\n    print("Gaz")\n____ s > 0:\n    print("Sıvı")\nelse:\n    print("Katı")', [['elif']],
          acikla='Yeni bir koşul sormak için elif kullanılır.', beklenen='Sıvı'),
  tamamla('Program −3 için “negatif” yazsın. Boşluğa hangi karşılaştırma işareti gelmeli?',
          'n = -3\nif n > 0:\n    print("pozitif")\nelif n ____ 0:\n    print("negatif")\nelse:\n    print("sıfır")', [['<']],
          acikla='Negatif sayılar 0’dan küçüktür: n &lt; 0.', beklenen='negatif'),
  duzelt('Not 90 iken program yalnız “Takdir” yazmalı ama “Teşekkür”ü de yazıyor. Hatalı satırı bul ve düzelt.',
         'o = 90\nif o >= 85:\n    print("Takdir")\nif o >= 70:\n    print("Teşekkür")\nelse:\n    print("Geçti")', 4, ['elif o >= 70:'],
         acikla='İkinci soru ayrı bir if olunca o da çalışır. elif ile yazılırsa ilk doğru koşulda durulur.'),
  duzelt('Program sayının işaretini yazmalı ama çalışmıyor. Hatalı satırı bul ve düzelt.',
         'n = -7\nif n > 0:\n    print("pozitif")\nelse if n < 0:\n    print("negatif")\nelse:\n    print("sıfır")', 4, ['elif n < 0:'],
         acikla='Python’da “else if” yazılmaz; ikisinin birleşimi elif’tir (SyntaxError).')]),
 S('3.5', [
  tamamla('Çekilecek tutar bakiyeden küçükse ve 50’nin katıysa bakiyeden düşülsün; program 1100 yazsın. Boşluğa hangi işaret gelmeli?',
          'b = 1500\nt = 400\nif t <= b:\n    if t % 50 ____ 0:\n        b -= t\nprint(b)', [['==']],
          acikla='50’nin katı olmak, 50’ye bölümünden kalanın 0 olması demektir: t % 50 == 0.', beklenen='1100'),
  tamamla('Pozitif tek sayı için program “pozitif tek” yazsın. Boşluğa hangi anahtar kelime gelmeli?',
          's = 7\nif s > 0:\n    if s % 2 == 0:\n        print("pozitif çift")\n    ____:\n        print("pozitif tek")', [['else']],
          acikla='İçteki if’in else’i, içteki if ile aynı girintide yazılır.', beklenen='pozitif tek'),
  duzelt('16 yaşındaki biri için program “Yaş tutmuyor” yazmalı ama “Kiralayabilir” yazıyor. Hatalı satırı bul ve düzelt.',
         'y = 16\ne = True\nif y <= 18:\n    if e:\n        print("Kiralayabilir")\n    else:\n        print("Ehliyet yok")\nelse:\n    print("Yaş tutmuyor")', 3, ['if y >= 18:'],
         acikla='Dış koşul ters kurulmuş. 18 ve üstü için y &gt;= 18 sorulmalı.'),
  duzelt('Bakiye 1500, çekilen 400; program kalan bakiyeyi (1100) yazmalı ama 1900 yazıyor. Hatalı satırı bul ve düzelt.',
         'b = 1500\nt = 400\nif t <= b:\n    if t % 50 == 0:\n        b += t\nprint(b)', 5, ['b -= t', 'b = b - t'],
         acikla='Para çekilince bakiye azalır: b -= t.')]),
 S('3.6', [
  tamamla('Kullanıcı “EVET” yazsa da program “Devam” yazsın. Boşluğa hangi metot gelmeli?',
          'c = "EVET"\nif c.____() == "evet":\n    print("Devam")', [['lower']], acikla='lower() yazıyı küçük harfe çevirir; böylece büyük/küçük harf farkı ortadan kalkar.', beklenen='Devam'),
  tamamla('Kullanıcı boşluklarla “  evet  ” yazsa da program “Devam” yazsın. Boşluğa hangi metot gelmeli?',
          'c = "  evet  "\nif c.____() == "evet":\n    print("Devam")', [['strip']], acikla='strip() baştaki ve sondaki boşlukları atar.', beklenen='Devam'),
  duzelt('Kullanıcı “Evet” yazınca program “Devam” yazmalı ama “Dur” yazıyor. Hatalı satırı bul ve düzelt.',
         'c = "Evet"\nif c == "evet":\n    print("Devam")\nelse:\n    print("Dur")', 2, ['if c.lower() == "evet":', 'if c.strip().lower() == "evet":', 'if c.lower().strip() == "evet":'],
         acikla='"Evet" ile "evet" farklı yazılardır. Karşılaştırmadan önce lower() ile küçült.'),
  duzelt('Program adı büyük harfle (ALİ) yazmalı ama tuhaf bir yazı çıkıyor. Hatalı satırı bul ve düzelt.',
         'ad = "ali"\nprint(ad.upper)', 2, ['print(ad.upper())'],
         acikla='Metot çağrılırken sonuna () yazılmalı; yoksa metodun kendisi yazdırılır.')]),

 # ───────── Seviye 4 ─────────
 S('4.1', [
  tamamla('Program 1’den 5’e kadar sayıları alt alta yazsın. Boşluğu tamamla.',
          'i = 1\nwhile i <= 5:\n    print(i)\n    ____', [['i += 1', 'i = i + 1']],
          acikla='Sayaç her turda artmazsa koşul hep doğru kalır ve döngü bitmez.', beklenen='1\n2\n3\n4\n5'),
  tamamla('Program 10, 8, 6, 4, 2 sayılarını alt alta yazsın (0 yazılmasın). Boşluğa hangi karşılaştırma işareti gelmeli?',
          'i = 10\nwhile i ____ 0:\n    print(i)\n    i -= 2', [['>', '!=']],
          acikla='i 0 olunca durmalı: i &gt; 0. &gt;= yazarsan 0 da yazılır.', beklenen='10\n8\n6\n4\n2'),
  gduzelt('Program 1, 2, 3 yazmalı ama girinti hatası veriyor. Hatalı satırın numarasını yaz; çözümde doğru girintiyi gör.',
          'i = 1\nwhile i <= 3:\nprint(i)\n    i += 1', 3, '    print(i)',
          acikla='while bloğundaki bütün satırlar aynı girintide (4 boşluk) olmalı (IndentationError).'),
  duzelt('Program 1’den 5’e kadar sayıları yazmalı ama 0’dan başlıyor. Hatalı satırı bul ve düzelt.',
         'i = 0\nwhile i <= 5:\n    print(i, end=" ")\n    i += 1', 1, ['i = 1'],
         acikla='Başlangıç değeri yanlış: sayaç 1’den başlamalı.')]),
 S('4.2', [
  tamamla('Program 1’den 5’e kadar sayıların toplamını (15) yazsın. Boşluğa hangi işleç gelmeli?',
          't = 0\ni = 1\nwhile i <= 5:\n    t ____ i\n    i += 1\nprint(t)', [['+=']],
          acikla='Her turda i, toplama eklenir: t += i.', beklenen='15'),
  tamamla('Program 1–10 arasındaki çift sayıların adedini (5) yazsın. Boşluğu tamamla.',
          's = 0\ni = 1\nwhile i <= 10:\n    if i % 2 == 0:\n        ____\n    i += 1\nprint(s)', [['s += 1', 's = s + 1']],
          acikla='Sayan değişken, koşul doğru olduğunda 1 artar.', beklenen='5'),
  duzelt('Program 1’den 4’e kadar sayıların toplamını (10) yazmalı ama 4 yazıyor. Hatalı satırı bul ve düzelt.',
         't = 0\ni = 1\nwhile i <= 4:\n    t = i\n    i += 1\nprint(t)', 4, ['t += i', 't = t + i'],
         acikla='t = i her turda eski toplamı silip yerine i’yi koyar. Biriktirmek için t += i yazılmalı.'),
  duzelt('Program 1’den 5’e kadar sayıların toplamını (15) yazmalı ama 10 yazıyor. Hatalı satırı bul ve düzelt.',
         't = 0\ni = 1\nwhile i < 5:\n    t += i\n    i += 1\nprint(t)', 3, ['while i <= 5:', 'while i < 6:'],
         acikla='i &lt; 5 olunca 5 toplanmadan döngü biter. 5’i de katmak için i &lt;= 5 yazılmalı.')]),
 S('4.3', [
  tamamla('Program 1’den 5’e kadar sayıları alt alta yazsın. Boşluğa hangi sayı gelmeli?',
          'for i in range(1, ____):\n    print(i)', [['6']], acikla='range’in bitiş değeri dâhil değildir; 5’i de almak için 6 yazılır.', beklenen='1\n2\n3\n4\n5'),
  tamamla('Program 0, 5 ve 10’u alt alta yazsın. Boşluğa hangi sayı gelmeli?',
          'for i in range(0, 11, ____):\n    print(i)', [['5']], acikla='Üçüncü değer adımdır: beşer ilerle.', beklenen='0\n5\n10'),
  duzelt('Program 1’den 10’a kadar sayıların toplamını (55) yazmalı ama 45 yazıyor. Hatalı satırı bul ve düzelt.',
         't = 0\nfor i in range(1, 10):\n    t += i\nprint(t)', 2, ['for i in range(1, 11):'],
         acikla='range(1, 10) 10’u almaz; bitiş bir fazla verilmeli: range(1, 11).'),
  duzelt('Program üç kez “Merhaba” yazmalı ama çalışmıyor. Hatalı satırı bul ve düzelt.',
         'for i in range(3)\n    print("Merhaba")', 1, ['for i in range(3):'],
         acikla='for satırının sonunda iki nokta (:) olmalı (SyntaxError).')]),
 S('4.4', [
  tamamla('Program 1, 2, 3 yazıp 4’e gelince döngüyü bitirsin. Boşluğa hangi anahtar kelime gelmeli?',
          'for i in range(1, 10):\n    if i == 4:\n        ____\n    print(i)', [['break']],
          acikla='break döngüyü tamamen bitirir.', beklenen='1\n2\n3'),
  tamamla('Program 1’den 5’e kadar sayıları yazsın ama 3’ü atlasın. Boşluğa hangi anahtar kelime gelmeli?',
          'for i in range(1, 6):\n    if i == 3:\n        ____\n    print(i)', [['continue']],
          acikla='continue yalnızca o turu atlar; döngü sonraki sayıyla sürer.', beklenen='1\n2\n4\n5'),
  duzelt('Program 1–7 arasında 3’ün katı olmayan sayıları (1 2 4 5 7) yazmalı ama yalnız 1 ve 2’yi yazıyor. Hatalı satırı bul ve düzelt.',
         'for i in range(1, 8):\n    if i % 3 == 0:\n        break\n    print(i, end=" ")', 3, ['continue'],
         acikla='break döngüyü 3’te bitirir. Yalnız o turu atlamak için continue gerekir.'),
  duzelt('Program sayacı 5’e gelince durup 5 yazmalı ama 6 yazıyor. Hatalı satırı bul ve düzelt.',
         'i = 0\nwhile True:\n    i += 1\n    if i > 5:\n        break\nprint(i)', 4, ['if i == 5:', 'if i >= 5:'],
         acikla='i &gt; 5 ancak i 6 olunca doğru olur. 5’te durmak için i == 5 (ya da i &gt;= 5) sorulmalı.')]),
 S('4.5', [
  tamamla('Program 3 satır, her satırda 4 yıldız (****) yazsın. Boşluğa hangi sayı gelmeli?',
          'for i in range(3):\n    for j in range(____):\n        print("*", end="")\n    print()', [['4']],
          acikla='İçteki döngü bir satırdaki yıldız sayısını belirler.', beklenen='****\n****\n****'),
  tamamla('Program 1, 12, 123 satırlarını alt alta yazsın. Boşluğu tamamla.',
          'for i in range(1, 4):\n    for j in range(1, ____):\n        print(j, end="")\n    print()', [['i + 1']],
          acikla='Her satırda 1’den i’ye kadar yazılır; bitiş dâhil olmadığı için i + 1.', beklenen='1\n12\n123'),
  gduzelt('Program 2 satır, her satırda 3 yıldız (***) yazmalı ama her yıldızı ayrı satıra yazıyor. Hatalı satırın numarasını yaz; çözümde doğru girintiyi gör.',
          'for i in range(2):\n    for j in range(3):\n        print("*", end="")\n        print()', 4, '    print()',
          acikla='print() içteki döngünün içinde kalmış. Satırı bitirmesi için dıştaki döngü hizasına (4 boşluk) alınmalı.'),
  duzelt('İki zar atılıyor; program toplamı 7 olan durumların sayısını (6) yazmalı ama 5 yazıyor. Hatalı satırı bul ve düzelt.',
         's = 0\nfor a in range(1, 7):\n    for b in range(1, 6):\n        if a + b == 7:\n            s += 1\nprint(s)', 3, ['for b in range(1, 7):'],
         acikla='İkinci zar da 1’den 6’ya kadar olmalı; range(1, 6) 6’yı almaz.')]),
 S('4.6', [
  tamamla('Gizli sayı 37; kullanıcı sırayla 50, 25, 37 yazıyor. Program doğru ipuçlarını versin. Boşluğa hangi karşılaştırma işareti gelmeli?',
          'gizli = 37\ntahmin = int(input("Tahmin: "))\nwhile tahmin != gizli:\n    if tahmin ____ gizli:\n        print("Daha büyük")\n    else:\n        print("Daha küçük")\n    tahmin = int(input("Tahmin: "))\nprint("Bildin!")',
          [['<']], inp=['50', '25', '37'], acikla='Tahmin gizli sayıdan küçükse “Daha büyük” ipucu verilir.',
          beklenen='Tahmin: 50\nDaha küçük\nTahmin: 25\nDaha büyük\nTahmin: 37\nBildin!'),
  tamamla('Program her tahminde deneme sayısını artırsın ve sonunda “3 denemede bildin” yazsın. Boşluğa hangi işleç gelmeli?',
          'gizli = 37\ndeneme = 0\ntahmin = 0\nwhile tahmin != gizli:\n    tahmin = int(input("Tahmin: "))\n    deneme ____ 1\nprint(deneme, "denemede bildin")',
          [['+=']], inp=['50', '25', '37'], acikla='Her turda deneme bir artar: deneme += 1.',
          beklenen='Tahmin: 50\nTahmin: 25\nTahmin: 37\n3 denemede bildin'),
  duzelt('Kullanıcı ilk denemede 37 yazıyor; program “Bildin!” yazmalı ama hep “Olmadı” diyor. Hatalı satırı bul ve düzelt.',
         'gizli = 37\nfor hak in range(3):\n    tahmin = input("Tahmin: ")\n    if tahmin == gizli:\n        print("Bildin!")\n        break\n    print("Olmadı")', 3,
         ['tahmin = int(input("Tahmin: "))'], inp=['37', '37', '37'],
         acikla='input() yazı verir: "37" ile 37 eşit değildir. int() ile sayıya çevir.'),
  duzelt('Gizli sayı 37; kullanıcı 50, 25, 37 yazıyor. Program ipuçlarını verip “Bildin!” yazmalı ama hiç çalışmıyor. Hatalı satırı bul ve düzelt.',
         'gizli = 37\ntahmin = int(input("Tahmin: "))\nwhile tahmin != gizli\n    if tahmin < gizli:\n        print("Daha büyük")\n    else:\n        print("Daha küçük")\n    tahmin = int(input("Tahmin: "))\nprint("Bildin!")', 3,
         ['while tahmin != gizli:'], inp=['50', '25', '37'],
         acikla='while satırının sonunda iki nokta (:) eksik (SyntaxError).')]),
]
