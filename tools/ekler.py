# -*- coding: utf-8 -*-
from kit import *
"""Ekler sayfası (sürüm 6): öğretmen kazanım tablosu, süre planı, proje değerlendirme ölçeği ve kurulu Python için isteğe bağlı atölye.
Atölyedeki kodlar tarayıcıda çalışmaz (tkinter, sqlite3); burada yalnızca derlenerek denetlenir."""

def K(code, name='Python'):
    """çalışmayan kod kutusu; içe aktarılırken kodun en azından derlendiği denetlenir"""
    code = code.strip('\n')
    assert compile(code, 'x', 'exec'), name
    return kod(code, name)

def kz(*maddeler): return '<br>'.join('• ' + m for m in maddeler)

# ───────────────────────── 1. Kazanımlar ─────────────────────────
KAZ = [
 (1, 'Algoritma ve Akış Şeması', [
  ('1.1', 'Program ve Algoritma: Bilgisayara İş Anlatmak', kz('Öğrenci günlük bir işi sıralı, açık ve sonlu adımlarla algoritma olarak yazar.', 'Öğrenci verilen bir algoritmayı adım adım izleyerek sonucunu bulur.', 'Öğrenci adımların sırası değiştiğinde sonucun nasıl bozulduğunu açıklar.')),
  ('1.2', 'İşlem Önceliği: Bilgisayar Hesabı Hangi Sırayla Yapar?', kz('Öğrenci parantez, çarpma/bölme ve toplama/çıkarma önceliğine göre bir ifadeyi adım adım hesaplar.', 'Öğrenci karşılaştırma sonucunun sayı değil doğru/yanlış olduğunu açıklar.', 'Öğrenci “ve / veya” ile kurulan bileşik koşulun sonucunu bulur.')),
  ('1.3', 'Akış Şeması: Algoritmayı Çizmek', kz('Öğrenci akış şemasının dört temel şeklini tanır ve görevlerini söyler.', 'Öğrenci yazılı bir algoritmayı akış şemasına, akış şemasını yazılı algoritmaya çevirir.')),
  ('1.4', 'Akışta Karar: Yol İkiye Ayrılıyor', kz('Öğrenci karar kutusu içeren bir akış şeması çizer.', 'Öğrenci ikiden fazla durumu ardışık kararlarla ayırt eden bir şema kurar.')),
  ('1.5', 'Akışta Döngü: Aynı İşi Tekrar Etmek', kz('Öğrenci sayaçlı bir döngüyü akış şemasında gösterir.', 'Öğrenci döngüde toplam biriktiren ve koşula uyanları sayan bir algoritma yazar.', 'Öğrenci bir döngünün başlangıç, koşul ve değişim öğelerini ayırt eder.')),
 ]),
 (2, 'Python’a İlk Adım', [
  ('2.1', 'Python Nedir, Nasıl Çalıştırılır?', kz('Öğrenci bir programı etkileşimli kabukta ve dosya olarak çalıştırır.', 'Öğrenci yorumlayıcının programı satır satır çalıştırdığını açıklar.')),
  ('2.2', 'print(): Ekrana Yazdırmak', kz('Öğrenci print() ile yazı ve hesap sonucu yazdırır.', 'Öğrenci tırnaklı yazı ile tırnaksız hesabı ayırt eder.', 'Öğrenci tırnak ve parantez kaynaklı üç sık hatayı düzeltir.')),
  ('2.3', 'Çıktıyı Biçimlendirmek ve Yorum Satırı', kz('Öğrenci yorum satırı yazar ve amacını açıklar.', 'Öğrenci \\n, sep ve end ile çıktının düzenini değiştirir.')),
  ('2.4', 'Değişkenler: Değere Ad Vermek', kz('Öğrenci değişken oluşturur ve değerini değiştirir.', 'Öğrenci adlandırma kurallarına uyan, anlamlı değişken adları seçer.')),
  ('2.5', 'Veri Türleri: Sayı, Ondalıklı Sayı, Yazı, Doğru/Yanlış', kz('Öğrenci int, float, str ve bool türlerini type() ile ayırt eder.', 'Öğrenci türün işlemin sonucunu nasıl belirlediğini örnekle açıklar.')),
  ('2.6', 'Aritmetik İşleçler ve İşlem Önceliği', kz('Öğrenci yedi aritmetik işleci (+, -, *, /, //, %, **) kullanır.', 'Öğrenci % ile tek/çift ve basamak gibi problemleri çözer.', 'Öğrenci Python’da işlem önceliğine göre bir ifadenin sonucunu bulur.')),
  ('2.7', 'input() ve Tür Dönüşümü: Kullanıcıyla Konuşmak', kz('Öğrenci input() ile veri alır ve int()/float() ile dönüştürür.', 'Öğrenci input()’un her zaman yazı verdiğini açıklar.', 'Öğrenci dönüşüm hatasının (ValueError) nedenini söyler.')),
  ('2.8', 'Kısa Atama ve Yazı Biçimlendirme', kz('Öğrenci +=, -= gibi kısa atama işleçlerini kullanır.', 'Öğrenci f-string ile değişkenleri cümle içine yerleştirir ve ondalık basamağı sınırlar.')),
 ]),
 (3, 'Karar Yapıları', [
  ('3.1', 'if: Koşula Göre Davranmak', kz('Öğrenci doğru girintiyle tek koşullu if yazar.', 'Öğrenci girintinin bloğu belirlediğini açıklar.')),
  ('3.2', 'if-else: İki Yoldan Biri', kz('Öğrenci iki yollu kararı if-else ile yazar.', 'Öğrenci tek/çift, geçti/kaldı gibi problemleri çözer.')),
  ('3.3', 'Karşılaştırma ve Mantıksal İşleçler: and, or, not', kz('Öğrenci altı karşılaştırma işlecini doğru kullanır.', 'Öğrenci and, or, not ile bileşik koşul yazar ve sonucunu önceden bulur.')),
  ('3.4', 'if-elif-else: İkiden Fazla Durum', kz('Öğrenci not aralığı gibi çok durumlu kararı elif ile yazar.', 'Öğrenci koşulların sırasının sonucu nasıl etkilediğini açıklar.')),
  ('3.5', 'İç İçe if: Kararın İçinde Karar', kz('Öğrenci iç içe if ile kademeli karar yazar.', 'Öğrenci iç içe if ile and kullanımını karşılaştırıp uygun olanı seçer.')),
  ('3.6', 'Büyük/Küçük Harf Duyarlılığı ve Karar Uygulamaları', kz('Öğrenci lower(), upper() ve strip() ile girdiyi temizler.', 'Öğrenci girdiye duyarsız bir menü ya da parola denetimi yazar.')),
 ]),
 (4, 'Döngüler', [
  ('4.1', 'while: Koşul Doğru Oldukça Tekrarla', kz('Öğrenci başlangıç, koşul ve değişimi olan bir while döngüsü yazar.', 'Öğrenci döngüyü tur tur izleyip iz tablosu doldurur.', 'Öğrenci sonsuz döngünün nedenini açıklar.')),
  ('4.2', 'Sayaç, Toplam ve Sayma', kz('Öğrenci döngüde toplam biriktirir ve koşula uyanları sayar.', 'Öğrenci girilen sayıların en büyüğünü ve en küçüğünü bulur.')),
  ('4.3', 'for ve range(): Belirli Sayıda Tekrar', kz('Öğrenci range() ile başlangıç, bitiş ve adım vererek for döngüsü yazar.', 'Öğrenci while ile for arasında probleme uygun olanı seçer ve nedenini açıklar.')),
  ('4.4', 'break, continue ve while True', kz('Öğrenci break ile döngüyü bitirir, continue ile turu atlar.', 'Öğrenci çıkışı içeriden verilen while True menüsü yazar.')),
  ('4.5', 'İç İçe Döngüler', kz('Öğrenci iç içe döngüyle çarpım tablosu ve yıldız deseni üretir.', 'Öğrenci iç döngünün dış döngünün her turunda baştan çalıştığını açıklar.')),
  ('4.6', 'Uygulama: Sayı Tahmin Oyunu', kz('Öğrenci önce algoritmasını yazıp sonra tahmin oyununu adım adım geliştirir.', 'Öğrenci deneme sayacı, hak sınırı ve geçersiz giriş denetimi ekler.')),
  ('4.7', 'Fonksiyonlara İlk Adım: def', kz('Öğrenci def ile parametresiz ve tek parametreli fonksiyon tanımlar ve çağırır.', 'Öğrenci tanımlamanın çalıştırmak olmadığını, kodun ancak çağrıyla çalıştığını açıklar.', 'Öğrenci tekrar eden bir çıktı bloğunu fonksiyona taşır.')),
  ('4.8', 'Algoritma Atölyesi', kz('Öğrenci asal sayı, EBOB/EKOK ve sayı palindromu denetimini döngüyle yazar.', 'Öğrenci Fibonacci dizisini ve mükemmel/Armstrong sayıları üreten programı yazar.', 'Öğrenci bir algoritmayı önce kâğıtta izleyip sonra koda döker ve sonucunu sınar.')),
 ]),
 (5, 'Veri Yapıları', [
  ('5.1', 'Yazıda İndeks ve Dilim', kz('Öğrenci pozitif/negatif indeks ve dilimle yazıdan parça alır.', 'Öğrenci yazının değiştirilemez olduğunu açıklar; in ile arama yapar.')),
  ('5.2', 'Yazı Metotları', kz('Öğrenci find, count, replace, split ve join metotlarını kullanır.', 'Öğrenci isdigit gibi denetleme metotlarıyla girdiyi sınar.')),
  ('5.3', 'Liste: Tek Adla Çok Değer', kz('Öğrenci liste oluşturur; indeksle okur ve değiştirir.', 'Öğrenci append, insert, remove, pop ile eleman ekler ve siler.')),
  ('5.4', 'Liste Metotları ve Hazır Fonksiyonlar', kz('Öğrenci sum, max, min, len ile listeden özet bilgi çıkarır.', 'Öğrenci sort() ile sorted() arasındaki farkı ayırt eder.')),
  ('5.5', 'Listede Döngü', kz('Öğrenci eleman üzerinden ve indeks üzerinden gezinmeyi ayırt eder.', 'Öğrenci koşula uyan elemanları bulur ve yeni listede toplar.', 'Öğrenci aynı sıradaki iki listeyi birlikte işler.')),
  ('5.6', 'Demet (tuple)', kz('Öğrenci demet oluşturur; paketleme ve açma yapar.', 'Öğrenci demeti listeden ayıran değiştirilemezlik özelliğini açıklar.')),
  ('5.7', 'Sözlük: Anahtar–Değer Çiftleri', kz('Öğrenci sözlüğe ekleme, güncelleme ve silme yapar.', 'Öğrenci olmayan anahtar için .get() kullanır.', 'Öğrenci items() ile sözlükte gezinir.')),
  ('5.8', 'Küme (set)', kz('Öğrenci küme ile tekrar eden değerleri ayıklar.', 'Öğrenci birleşim, kesişim ve fark işlemlerini kullanır.', 'Öğrenci liste, demet, sözlük ve küme arasından probleme uygun yapıyı seçer.')),
  ('5.9', 'İç İçe Yapılar ve Kopyalama', kz('Öğrenci sözlük listesi ve liste içinde liste gibi iç içe yapılarda veriye erişir.', 'Öğrenci <code>b = a</code> ile copy() ve deepcopy() arasındaki farkı örnekle açıklar.')),
  ('5.10', 'Liste Üreteçleri, Sıralama ve Filtreleme', kz('Öğrenci döngüyle yazılmış bir listeyi liste üreteciyle (koşullu ya da koşulsuz) yeniden yazar.', 'Öğrenci sorted() ve reverse ile sıralar; koşula göre filtreler.')),
 ]),
 (6, 'Fonksiyonlar ve Modüller', [
  ('6.1', 'Fonksiyon Tanımlamak: def', kz('Öğrenci programın akışını fonksiyon çağrılarıyla izler.', 'Öğrenci uzun bir programı anlamlı adlı fonksiyonlara böler.')),
  ('6.2', 'Parametreler ve Argümanlar', kz('Öğrenci birden çok parametreli fonksiyonu sıra ve adla çağırır.', 'Öğrenci varsayılan değerli parametre tanımlar.')),
  ('6.3', 'return: Sonucu Geri Vermek', kz('Öğrenci print ile return arasındaki farkı ayırt eder.', 'Öğrenci sonucu return ile döndüren ve başka hesaplarda kullanılan fonksiyon yazar.')),
  ('6.4', 'Etki Alanı: Yerel ve Global Değişkenler', kz('Öğrenci yerel ve global değişkeni ayırt eder.', 'Öğrenci global yerine parametre ve return kullanmanın neden daha iyi olduğunu açıklar.')),
  ('6.5', 'Gömülü Fonksiyonlar', kz('Öğrenci abs, round, divmod gibi sayı fonksiyonlarını kullanır.', 'Öğrenci zip, enumerate, any, all ile topluluklar üzerinde işlem yapar.', 'Öğrenci help() ile bir fonksiyonun belgesini okur.')),
  ('6.6', 'Modüller: math ve random', kz('Öğrenci üç import biçimini kullanır ve farklarını açıklar.', 'Öğrenci math ve random modüllerinin fonksiyonlarıyla problem çözer.')),
  ('6.7', 'Zaman Modülleri ve Kendi Modülün', kz('Öğrenci time ve datetime ile süre ölçer, tarih hesaplar.', 'Öğrenci kendi modülünü yazar ve başka bir dosyadan içe aktarır.')),
  ('6.8', 'Hata Yakalama: try-except', kz('Öğrenci sözdizimi, çalışma ve mantık hatasını ayırt eder; traceback okur.', 'Öğrenci try-except ile hatayı yakalar ve geçerli değer gelene kadar girdi ister.')),
 ]),
 (7, 'İleri Konular ve Proje', [
  ('7.1', 'Dosya Okuma ve Yazma', kz('Öğrenci with open ile dosyaya yazar ve dosyadan okur; kipleri ayırt eder.', 'Öğrenci okunan satırları ayrıştırır; dosya yoksa hatayı yakalar.')),
  ('7.2', 'JSON ile Veri Saklamak', kz('Öğrenci liste ve sözlükleri JSON dosyasına kaydeder ve geri yükler.', 'Öğrenci dışarıdan (ör. yapay zekâdan) gelen JSON verisini denetler.')),
  ('7.3', 'Sınıf ve Nesne', kz('Öğrenci __init__ ve metotları olan bir sınıf tanımlar.', 'Öğrenci aynı sınıftan birden çok nesne üretip kullanır.')),
  ('7.4', 'Turtle ile Çizim', kz('Öğrenci turtle ile döngü kullanarak çokgen ve desen çizer.', 'Öğrenci çizim programını sürüm vererek geliştirir.')),
  ('7.5', 'Proje: Not Hesaplama Sistemi', kz('Öğrenci bir problemi analiz edip fonksiyonlara bölünmüş bir program yazar ve test tablosuyla sınar.', 'Öğrenci yapay zekâyla yazılmış kodu okuyup test ederek denetler.', 'Öğrenci kişisel verinin KVKK ile korunduğunu açıklar.')),
  ('7.6', 'Proje: Rehber Uygulaması ve Portfolyo', kz('Öğrenci sözlük, JSON ve hata yakalamayla tam bir uygulama geliştirir.', 'Öğrenci Git ile sürüm takibi yapar, README ve .gitignore yazar.', 'Öğrenci projesini dijital portfolyosuna ekler.')),
 ]),
]
_n = sum(len(x[2]) for x in KAZ); assert _n == 51, _n
ek_kazanim = p('Aşağıdaki tablolar sürüm 6’daki bütün dersleri (7 seviye, %d ders) ve her dersin sonunda öğrencide gözlenmesi beklenen davranışları gösterir. Kazanımlar ölçülebilir fiillerle yazıldı (yazar, açıklar, ayırt eder); dersin föyü ve alıştırma seti bu kazanımları sınar.' % _n) + \
    tip('Nasıl kullanılır?', 'Yıllık plana ve ders defterine kazanımları buradan kopyalayabilirsin. Seviye sınavı sorularını hazırlarken her kazanıma en az bir soru düşmesine dikkat et.') + \
    ''.join(h3('Seviye %d — %s' % (n, ad)) + tw(['Ders', 'Kazanımlar'], [['<b>%s</b> %s' % (no, bas), k] for no, bas, k in dersler], ['34%', None]) for n, ad, dersler in KAZ)

# ───────────────────────── 2. Süre planı ─────────────────────────
PLAN = [
 ('1', 'Tanışma, kitabın kullanımı · 1.1 · 1.2', ''),
 ('2', '1.3 · 1.4', ''),
 ('3', '1.5 · <b>Seviye 1 sınavı</b>', 'Sınav'),
 ('4', '2.1 · 2.2', 'Python kurulumu ve IDLE da gösterilir.'),
 ('5', '2.3 · 2.4', ''),
 ('6', '2.5 · 2.6', ''),
 ('7', '2.7 · 2.8', ''),
 ('8', '<b>Tekrar</b> (Seviye 2 alıştırmaları) · <b>Seviye 2 sınavı</b>', 'Tekrar + sınav'),
 ('9', '3.1 · 3.2', ''),
 ('10', '3.3 · 3.4', ''),
 ('11', '3.5 · 3.6', ''),
 ('12', '<b>Seviye 3 sınavı</b> · <b>mini proje</b>: kararlı bir hesap/menü programı', 'Sınav + proje'),
 ('13', '4.1 · 4.2', ''),
 ('14', '4.3 · 4.4', ''),
 ('15', '4.5 · 4.6', ''),
 ('16', '4.7 · 4.8 (1. bölüm: asal, EBOB/EKOK)', ''),
 ('17', '4.8 (2. bölüm: palindrom, Fibonacci, mükemmel/Armstrong) · <b>Seviye 4 sınavı</b>', 'Sınav'),
 ('18', '<b>Dönem tekrarı</b>: Seviye 1–4 alıştırmaları, eksik föylerin tamamlanması', 'Tekrar (yarıyıl)'),
 ('19', '5.1 · 5.2', ''),
 ('20', '5.3 · 5.4', ''),
 ('21', '5.5 · 5.6', ''),
 ('22', '5.7 · 5.8', ''),
 ('23', '5.9 · 5.10', ''),
 ('24', '<b>Tekrar</b> (veri yapıları alıştırmaları) · <b>Seviye 5 sınavı</b>', 'Tekrar + sınav'),
 ('25', '6.1 · 6.2', ''),
 ('26', '6.3 · 6.4', ''),
 ('27', '6.5 · 6.6', ''),
 ('28', '6.7 · 6.8', ''),
 ('29', '<b>Seviye 6 sınavı</b> · <b>tekrar</b>: eski programları fonksiyonlara bölme', 'Sınav + tekrar'),
 ('30', '7.1 · 7.2', ''),
 ('31', '7.3 · 7.4', ''),
 ('32', '7.5 Proje: Not Hesaplama Sistemi (iki saat)', 'Proje'),
 ('33', '7.6 Proje: Rehber Uygulaması ve Portfolyo (iki saat)', 'Proje'),
 ('34', '<b>Bitirme projesi</b>: konu seçimi, analiz, ilk çalışan sürüm', 'Proje haftası'),
 ('35', '<b>Bitirme projesi</b>: test, README · <b>Seviye 7 sınavı</b>', 'Proje + sınav'),
 ('36', '<b>Proje sunumları</b> ve değerlendirme ölçeğiyle puanlama; yıl sonu', 'Sunum'),
]
assert len(PLAN) == 36
ek_sure = p('Plan bir öğretim yılını <b>36 hafta</b>, haftada <b>2 ders saati</b> (40’ar dakika) olarak varsayar: toplam 72 ders saati. Bir ders genellikle bir ders saatine sığar: kısa anlatım ve örnekler (15–20 dk), ardından atölye föyü (20–25 dk). Föyü bitiremeyen öğrenci kalanını ödev olarak tamamlar.') + \
    tw(['Hafta', 'Dersler ve etkinlikler', 'Not'], [list(r) for r in PLAN], ['12%', None, '22%']) + \
    tw(['Etkinlik', 'Süre (ders saati)'], [['Ders (51 ders; 4.8 iki saat)', '52'], ['Seviye sınavları (7)', '7'], ['Tekrar haftaları ve dönem tekrarı', '≈5'], ['Mini proje, bitirme projesi ve sunumlar', '≈8']], [None, '30%']) + \
    tip('Takvime uydurmak', 'Resmî tatiller ve okul etkinlikleri yüzünden genellikle 2–3 hafta kaybolur. Önce <b>tekrar haftalarını</b> (8, 18, 24, 29) kısalt ya da birleştir; ders ve sınav haftalarına dokunma. Sınıf hızlıysa tekrar haftalarını Ekler’deki isteğe bağlı atölyeye (Tkinter, SQLite) ayırabilirsin.') + \
    h3('Haftada 4 ders saati varsa') + \
    ol('İki haftalık satırları birleştir: bir haftada dört ders işlenir. Seviye 1–7 dersleri ve sınavları yaklaşık <b>18–20 haftada</b> biter.',
       'Her seviye sınavından önce bir saatlik tekrar bırak; sınavı haftanın son saatine koy.',
       'Kazanılan 14–16 haftayı uygulamaya ayır: 4.8 ve 5.10 için ek alıştırma setleri, 7.5–7.6 projelerine birer hafta daha, Ekler’deki Tkinter ve SQLite atölyeleri ve 4–5 haftalık bir bitirme projesi.',
       'Blok derslerde (2+2) ilk saati ders ve örneklere, ikinci saati föye ayırmak verimli olur.') + \
    h3('Üç düzeyli uygulama: minimum, normal, genişletme') + \
    p('Her dersin bütün örneklerine ve föyün tamamına her sınıfta zaman yetmez. Dersleri sınıfın hızına göre üç düzeyde planla; düzey dersten derse değişebilir.') + \
    tw(['Düzey', 'Derste yapılanlar', 'Ne zaman?'], [
        ['<b>Minimum</b> (40 dk’ya sığar)', '“Buraya nasıl geldik?”, numaralı adımların ilk örnekleri, “Ara kontrol”, “Şimdi kendin yap”, föyün ilk iki maddesi. Kalan föy ödev olur.', 'Kalabalık ya da yavaş ilerleyen sınıf; tatil nedeniyle kısalan hafta.'],
        ['<b>Normal</b> (1 ders saati + ödev)', 'Dersin bütün adımları, föyün tamamı, testin ve görevin sınıfta konuşulması; ikinci örnek ve alıştırma setleri ödev.', 'Planın varsaydığı durum.'],
        ['<b>Genişletme</b> (hızlı öğrenciler)', '“Daha fazla örnek” kutuları, “Tamamla ve düzelt” seti, ek ödevlerin Zor olanları, Ekler’deki Flowgorithm alıştırma seti.', 'Föyü erken bitiren öğrenci ya da 4 saatlik program.']], ['22%', None, '28%']) + \
    tip('Seviye projeleri', 'Seviye 1–6’nın son dersinde birer <b>seviye projesi</b> var (ATM, kafe fişi, akıllı ev, harcama takibi, kütüphane, stok takibi; Seviye 1–3 birer, 4–6 ikişer ders saati, toplam ≈9 saat). Bunları tekrar haftalarına (8, 18, 24, 29) ve seviye sınavından önceki saate yerleştir; zaman yoksa ödev olarak ver ve 100 puanlık ölçekle değerlendir. Projelerin örnek çözümleri öğretmen kitabındadır, öğrenci kitabında yoktur.')

# ───────────────────────── 3. Rubrik ─────────────────────────
RUB = [
 ('Çalışırlık ve doğruluk', 25, 'Program çalışmıyor ya da ilk denemede hata veriyor.', 'Çalışıyor ama bazı durumlarda yanlış sonuç veriyor.', 'İstenen işlerin hepsini doğru yapıyor; küçük kusurlar var.', 'Test tablosundaki bütün denemeleri (sınır değerler dahil) geçiyor.'),
 ('Kod düzeni ve okunabilirlik', 20, 'Anlamsız adlar (a, x1); tek parça, tekrar eden kod.', 'Adların bir kısmı anlamlı; fonksiyon az, tekrar var.', 'Anlamlı adlar; program fonksiyonlara bölünmüş; girinti düzgün.', 'Her fonksiyon tek iş yapıyor; docstring ve kısa yorumlar var; gereksiz kod yok.'),
 ('Hata yakalama ve girdi denetimi', 15, 'Hatalı girişte program çöküyor.', 'Bazı girişler denetleniyor; çoğu hata yakalanmıyor.', 'Sayı girişleri try-except ile korunuyor; geçersiz menü seçimi bildiriliyor.', 'Geçerli değer gelene kadar soruyor; dosya yoksa, boş veri gibi durumlar da ele alınmış.'),
 ('Kapsam ve özgünlük', 15, 'Ders örneğinin neredeyse aynısı.', 'Ders örneğine küçük eklemeler yapılmış.', 'İstenen bütün özellikler var; en az bir özgün özellik eklenmiş.', 'Kendi fikriyle genişletilmiş, birden çok konuyu (dosya/JSON, sınıf vb.) birleştiren özgün proje.'),
 ('Sunum, README ve açıklama', 15, 'README yok; öğrenci kodunu açıklayamıyor.', 'README eksik; kodun bir kısmını açıklayabiliyor.', 'README’de amaç, özellikler ve çalıştırma var; seçilen satırları açıklayabiliyor.', 'Sunum akıcı; her fonksiyonu ve tasarım kararlarını gerekçesiyle açıklıyor; soruları yanıtlıyor.'),
 ('Zaman yönetimi', 10, 'Ara teslimler yapılmadı; proje geç teslim.', 'Ara teslimlerin bir kısmı yapıldı.', 'Ara teslimler ve son teslim zamanında.', 'Zamanında teslim; sürüm geçmişi (Git ya da sürüm notları) düzenli ilerlemeyi gösteriyor.'),
]
assert sum(r[1] for r in RUB) == 100
def _aralik(w):
    a, b, c = round(w * .25), round(w * .5), round(w * .75)
    return ['0–%d' % a, '%d–%d' % (a + 1, b), '%d–%d' % (b + 1, c), '%d–%d' % (c + 1, w)]
ek_rubrik = p('Bu ölçek Ders 7.5–7.6 projeleri, bitirme projesi ve Ekler’deki atölye projeleri için yazıldı. Her ölçüt dört düzeyde tanımlanır; puan, ölçütün ağırlığı içinde düzeye göre verilir. Toplam <b>100 puan</b>.') + \
    tw(['Ölçüt (puan)', 'Başlangıç', 'Gelişiyor', 'Yeterli', 'Çok iyi'],
       [['<b>%s</b> (%d)' % (ad, w)] + ['%s<br><small>%s puan</small>' % (t, r) for t, r in zip(ts, _aralik(w))] for ad, w, *ts in RUB], ['20%', None, None, None, None]) + \
    h3('Kullanım notu') + \
    ol('Ölçeği proje başlamadan öğrencilerle paylaş; neye göre puanlanacaklarını bilsinler.',
       'Puanlamadan önce programı öğrencinin test tablosuyla ve kendi hazırladığın 3–4 girişle (biri hatalı giriş) çalıştır.',
       '“Sunum” ölçütünde öğrenciden rastgele seçtiğin iki satırı ya da bir fonksiyonu açıklamasını iste; açıklayamadığı kod onun kodu sayılmaz.',
       'Ara teslimleri (analiz, ilk çalışan sürüm, son sürüm) takvime önceden yaz; “Zaman yönetimi” bunlara göre puanlanır.',
       'Grup projelerinde her öğrenci kendi yazdığı fonksiyonları sunar; puan kişiye ayrı verilir.') + \
    box('note', 'Yapay zekâ kullanımı beyanı', p('Ders 7.5’teki <b>insan denetimi</b> ilkesine uygun olarak her proje README’sinde kısa bir beyan bulunur:') +
        ol('Yapay zekâ aracı kullandın mı? Kullandıysan hangisini, hangi iş için (fikir, hata ayıklama, kod parçası)?',
           'Araçtan aldığın kodu hangi dosyada, hangi fonksiyonda kullandın?',
           'O kodu nasıl denetledin: okudun mu, test tablosuyla denedin mi, neyi değiştirdin?') +
        p('Beyan edilmiş ve denetlenmiş kullanım puan kaybettirmez; öğrenci o kodu açıklayabildiği sürece kendi işi sayılır. Beyan edilmemiş ya da açıklanamayan kod “Sunum” ve “Kapsam ve özgünlük” ölçütlerinde <b>Başlangıç</b> düzeyinde değerlendirilir. Projede gerçek kişilerin verisi (ad, numara, not) bulunmamalıdır.'))

# ───────────────────────── 4. Atölye: Tkinter ─────────────────────────
TK1 = '''
import tkinter as tk

pencere = tk.Tk()
pencere.title("Hesap Makinesi")
pencere.geometry("320x220")

pencere.mainloop()
'''
TK2 = '''
import tkinter as tk

pencere = tk.Tk()
pencere.title("Hesap Makinesi")

tk.Label(pencere, text="1. sayı:").grid(row=0, column=0, padx=5, pady=5)
kutu1 = tk.Entry(pencere, width=12)
kutu1.grid(row=0, column=1, columnspan=2, padx=5, pady=5)

tk.Label(pencere, text="2. sayı:").grid(row=1, column=0, padx=5, pady=5)
kutu2 = tk.Entry(pencere, width=12)
kutu2.grid(row=1, column=1, columnspan=2, padx=5, pady=5)

pencere.mainloop()
'''
TK3 = '''
# kutu1 ve kutu2'nin altına eklenir
dugme_topla = tk.Button(pencere, text="+", width=4)
dugme_topla.grid(row=2, column=0, padx=3, pady=3)
dugme_cikar = tk.Button(pencere, text="-", width=4)
dugme_cikar.grid(row=2, column=1, padx=3, pady=3)
dugme_carp = tk.Button(pencere, text="*", width=4)
dugme_carp.grid(row=2, column=2, padx=3, pady=3)
dugme_bol = tk.Button(pencere, text="/", width=4)
dugme_bol.grid(row=2, column=3, padx=3, pady=3)
'''
TK4 = '''
islem = tk.StringVar(value="+")          # seçilen işlem burada saklanır

def sec_topla():
    islem.set("+")

def sec_cikar():
    islem.set("-")

def sec_carp():
    islem.set("*")

def sec_bol():
    islem.set("/")

dugme_topla = tk.Button(pencere, text="+", width=4, command=sec_topla)
dugme_topla.grid(row=2, column=0, padx=3, pady=3)
# öteki üç düğmeye de command=sec_cikar, sec_carp, sec_bol ekle

tk.Label(pencere, text="İşlem:").grid(row=3, column=0)
tk.Label(pencere, textvariable=islem).grid(row=3, column=1)   # seçim ekranda görünür
'''
TK5 = '''
sonuc = tk.Label(pencere, text="Sonuç: ")
sonuc.grid(row=5, column=0, columnspan=4, pady=8)

def hesapla():
    try:
        a = float(kutu1.get().replace(",", "."))
        b = float(kutu2.get().replace(",", "."))
    except ValueError:
        sonuc.config(text="Lütfen iki kutuya da sayı yaz.")
        return
    secim = islem.get()
    try:
        if secim == "+":
            cevap = a + b
        elif secim == "-":
            cevap = a - b
        elif secim == "*":
            cevap = a * b
        else:
            cevap = a / b
    except ZeroDivisionError:
        sonuc.config(text="Sıfıra bölünemez!")
        return
    sonuc.config(text=f"Sonuç: {round(cevap, 4)}")

tk.Button(pencere, text="=", width=18, command=hesapla).grid(row=4, column=0, columnspan=4, pady=5)
'''
TKTAM = '''
# hesap_makinesi.py — iki sayı ve dört işlemle güvenli hesap makinesi
import tkinter as tk


def sec_topla():
    islem.set("+")


def sec_cikar():
    islem.set("-")


def sec_carp():
    islem.set("*")


def sec_bol():
    islem.set("/")


def sayi_oku(kutu):
    """Kutudaki yazıyı sayıya çevirir; virgülü de kabul eder."""
    return float(kutu.get().strip().replace(",", "."))


def hesapla():
    try:
        a = sayi_oku(kutu1)
        b = sayi_oku(kutu2)
    except ValueError:
        sonuc.config(text="Lütfen iki kutuya da sayı yaz.", fg="red")
        return
    secim = islem.get()
    try:
        if secim == "+":
            cevap = a + b
        elif secim == "-":
            cevap = a - b
        elif secim == "*":
            cevap = a * b
        else:
            cevap = a / b
    except ZeroDivisionError:
        sonuc.config(text="Sıfıra bölünemez!", fg="red")
        return
    sonuc.config(text=f"{a:g} {secim} {b:g} = {round(cevap, 4):g}", fg="black")


def temizle():
    kutu1.delete(0, tk.END)
    kutu2.delete(0, tk.END)
    sonuc.config(text="Sonuç: ", fg="black")


pencere = tk.Tk()
pencere.title("Hesap Makinesi")
islem = tk.StringVar(value="+")

tk.Label(pencere, text="1. sayı:").grid(row=0, column=0, padx=5, pady=5)
kutu1 = tk.Entry(pencere, width=14)
kutu1.grid(row=0, column=1, columnspan=3, padx=5, pady=5)
tk.Label(pencere, text="2. sayı:").grid(row=1, column=0, padx=5, pady=5)
kutu2 = tk.Entry(pencere, width=14)
kutu2.grid(row=1, column=1, columnspan=3, padx=5, pady=5)

tk.Button(pencere, text="+", width=4, command=sec_topla).grid(row=2, column=0, padx=3, pady=3)
tk.Button(pencere, text="-", width=4, command=sec_cikar).grid(row=2, column=1, padx=3, pady=3)
tk.Button(pencere, text="*", width=4, command=sec_carp).grid(row=2, column=2, padx=3, pady=3)
tk.Button(pencere, text="/", width=4, command=sec_bol).grid(row=2, column=3, padx=3, pady=3)

tk.Label(pencere, text="İşlem:").grid(row=3, column=0)
tk.Label(pencere, textvariable=islem, font=("Arial", 14)).grid(row=3, column=1)

tk.Button(pencere, text="=", width=10, command=hesapla).grid(row=4, column=0, columnspan=2, pady=5)
tk.Button(pencere, text="Temizle", width=10, command=temizle).grid(row=4, column=2, columnspan=2, pady=5)

sonuc = tk.Label(pencere, text="Sonuç: ", font=("Arial", 12))
sonuc.grid(row=5, column=0, columnspan=4, pady=8)

pencere.mainloop()
'''

# ───────────────────────── 4. Atölye: SQLite ─────────────────────────
SQ1 = '''
import sqlite3

baglanti = sqlite3.connect("okul.db")     # dosya yoksa oluşturulur
imlec = baglanti.cursor()
print("Veritabanına bağlanıldı")
baglanti.close()
'''
SQ2 = '''
import sqlite3

baglanti = sqlite3.connect("okul.db")
baglanti.execute("""
    CREATE TABLE IF NOT EXISTS ogrenciler (
        no    INTEGER PRIMARY KEY AUTOINCREMENT,
        ad    TEXT NOT NULL,
        sinif TEXT,
        puan  INTEGER
    )
""")
baglanti.commit()
baglanti.close()
'''
SQ3 = '''
ad = "Ada Deneme"
sinif = "10-A"
puan = 85
baglanti.execute("INSERT INTO ogrenciler (ad, sinif, puan) VALUES (?, ?, ?)", (ad, sinif, puan))
baglanti.commit()
'''
SQ3K = '''
# YANLIŞ — böyle yazma!
ad = input("Ad: ")
baglanti.execute(f"INSERT INTO ogrenciler (ad) VALUES ('{ad}')")
'''
SQ4 = '''
satirlar = baglanti.execute("SELECT no, ad, sinif, puan FROM ogrenciler ORDER BY ad").fetchall()
for no, ad, sinif, puan in satirlar:
    print(f"{no:>3}  {ad:<15} {sinif:<6} {puan}")

ortalama = baglanti.execute("SELECT AVG(puan) FROM ogrenciler").fetchone()[0]
if ortalama is None:
    print("Henüz kayıt yok")
else:
    print(f"Sınıf ortalaması: {ortalama:.2f}")
'''
SQ5 = '''
baglanti.execute("UPDATE ogrenciler SET puan = ? WHERE no = ?", (90, 1))
baglanti.commit()

imlec = baglanti.execute("DELETE FROM ogrenciler WHERE no = ?", (2,))
baglanti.commit()
print(imlec.rowcount, "kayıt silindi")     # 0 ise o numarada kayıt yoktu
'''
SQTAM = '''
# ogrenci_kaydi.py — SQLite ile öğrenci kayıt programı (yalnızca uydurma verilerle dene!)
import sqlite3

DOSYA = "okul.db"


def baglan(dosya=DOSYA):
    baglanti = sqlite3.connect(dosya)
    baglanti.execute("""
        CREATE TABLE IF NOT EXISTS ogrenciler (
            no    INTEGER PRIMARY KEY AUTOINCREMENT,
            ad    TEXT NOT NULL,
            sinif TEXT,
            puan  INTEGER
        )
    """)
    baglanti.commit()
    return baglanti


def ekle(baglanti, ad, sinif, puan):
    """Yeni öğrenci ekler, verilen numarayı döndürür."""
    imlec = baglanti.execute("INSERT INTO ogrenciler (ad, sinif, puan) VALUES (?, ?, ?)", (ad, sinif, puan))
    baglanti.commit()
    return imlec.lastrowid


def listele(baglanti):
    return baglanti.execute("SELECT no, ad, sinif, puan FROM ogrenciler ORDER BY no").fetchall()


def ortalama(baglanti):
    """Puan ortalaması; kayıt yoksa None."""
    return baglanti.execute("SELECT AVG(puan) FROM ogrenciler").fetchone()[0]


def guncelle(baglanti, no, puan):
    """Puanı değiştirir; o numarada kayıt varsa True döndürür."""
    imlec = baglanti.execute("UPDATE ogrenciler SET puan = ? WHERE no = ?", (puan, no))
    baglanti.commit()
    return imlec.rowcount == 1


def sil(baglanti, no):
    imlec = baglanti.execute("DELETE FROM ogrenciler WHERE no = ?", (no,))
    baglanti.commit()
    return imlec.rowcount == 1


def puan_iste(mesaj):
    while True:
        try:
            puan = int(input(mesaj))
        except ValueError:
            print("Sayı yazmalısın.")
            continue
        if 0 <= puan <= 100:
            return puan
        print("Puan 0 ile 100 arasında olmalı.")


def no_iste(mesaj):
    while True:
        try:
            return int(input(mesaj))
        except ValueError:
            print("Numara bir sayı olmalı.")


def menu():
    baglanti = baglan()
    while True:
        print("\\n1) Ekle  2) Listele  3) Ortalama  4) Puan güncelle  5) Sil  6) Çıkış")
        secim = input("Seçimin: ").strip()
        if secim == "1":
            ad = input("Ad: ").strip()
            if not ad:
                print("Ad boş olamaz.")
                continue
            sinif = input("Sınıf: ").strip()
            puan = puan_iste("Puan: ")
            print("Eklendi, numarası:", ekle(baglanti, ad, sinif, puan))
        elif secim == "2":
            satirlar = listele(baglanti)
            if not satirlar:
                print("Kayıt yok.")
            for no, ad, sinif, puan in satirlar:
                print(f"{no:>3}  {ad:<15} {sinif:<6} {puan}")
        elif secim == "3":
            ort = ortalama(baglanti)
            print("Kayıt yok." if ort is None else f"Ortalama: {ort:.2f}")
        elif secim == "4":
            no = no_iste("Öğrenci no: ")
            puan = puan_iste("Yeni puan: ")
            print("Güncellendi." if guncelle(baglanti, no, puan) else "Bu numarada öğrenci yok.")
        elif secim == "5":
            no = no_iste("Silinecek no: ")
            print("Silindi." if sil(baglanti, no) else "Bu numarada öğrenci yok.")
        elif secim == "6":
            baglanti.close()
            print("Güle güle!")
            break
        else:
            print("1–6 arasında bir seçim yap.")


if __name__ == "__main__":
    menu()
'''
ATOLYE_KODLARI = {'TK1': TK1, 'TK2': TK2, 'TK3': TK3, 'TK4': TK4, 'TK5': TK5, 'TKTAM': TKTAM,
                  'SQ1': SQ1, 'SQ2': SQ2, 'SQ3': SQ3, 'SQ3K': SQ3K, 'SQ4': SQ4, 'SQ5': SQ5, 'SQTAM': SQTAM}
for _ad, _kod in ATOLYE_KODLARI.items(): assert compile(_kod.strip('\n'), 'x', 'exec'), _ad
assert 'eval(' not in TKTAM and 'lambda' not in TKTAM + SQTAM

ek_atolye = p('Bu atölyedeki programlar <b>bu sayfada çalışmaz</b>: tarayıcıdaki Python’da pencere açan <code>tkinter</code> ve dosyaya yazan <code>sqlite3</code> yoktur. Bilgisayarına <b>python.org</b>’dan Python kurman gerekir; kurulumla birlikte gelen <b>IDLE</b> yeterlidir (File → New File, kaydet, F5 ile çalıştır). Kod kutularında “Çalıştır” düğmesi yoktur; kodu IDLE’a yazarak dene.') + \
    tip('Ne zaman?', 'Seviye 6 (fonksiyonlar, try-except) ve tercihen Seviye 7 bittikten sonra. İki atölye birbirinden bağımsızdır; her biri 2–4 ders saati sürer. Değerlendirmede “Proje değerlendirme ölçeği” kullanılabilir.') + \
    h3('A) Tkinter ile hesap makinesi') + \
    p('Tkinter, Python’la birlikte gelen pencere (grafik arayüz) kütüphanesidir. Hedef: iki sayı kutusu, dört işlem düğmesi ve bir “=” düğmesi olan bir hesap makinesi. Kullanıcının yazdığını doğrudan çalıştıran <code>eval()</code> gibi bir kısayol <b>kullanmıyoruz</b>: kutuya yazılan her şeyi kod olarak çalıştırmak tehlikelidir. Bunun yerine iki sayıyı <code>float()</code> ile okuyup işlemi kendimiz seçiyoruz.') + \
    step(1, '<b>Pencere.</b> <code>tk.Tk()</code> bir pencere oluşturur; <code>mainloop()</code> pencereyi açık tutar ve tıklamaları bekler. Bu satır programın <b>son</b> satırıdır.' + K(TK1, 'Python — adim1.py (kurulu Python’da çalışır)')) + \
    step(2, '<b>Etiket ve giriş kutuları.</b> <code>Label</code> yazı gösterir, <code>Entry</code> kullanıcının yazdığı kutudur. <code>grid(row=…, column=…)</code> her öğeyi bir tablonun hücresine yerleştirir.' + K(TK2, 'Python — adim2.py')) + \
    step(3, '<b>Düğmeler.</b> Dört işlem düğmesi 2. satırda yan yana dört sütuna yerleşir. Şimdilik tıklayınca bir şey olmaz.' + K(TK3, 'Python — adim3.py (parça)')) + \
    step(4, '<b>Tıklama fonksiyonu.</b> Düğmenin <code>command</code> değerine bir fonksiyonun <b>adı</b> yazılır (parantezsiz!): düğmeye basılınca Tkinter o fonksiyonu çağırır. Seçilen işlemi <code>StringVar</code> adlı bir kutuda saklıyoruz; ona bağlı etiket seçimi kendiliğinden gösterir.' + K(TK4, 'Python — adim4.py (parça)')) + \
    step(5, '<b>“=” ile hesap.</b> <code>kutu.get()</code> kutudaki yazıyı verir. Sayıya çevrilemezse <code>ValueError</code>, sıfıra bölmede <code>ZeroDivisionError</code> yakalanır (Ders 6.8); program çökmez, etikette uyarı görünür.' + K(TK5, 'Python — adim5.py (parça)')) + \
    warn('<code>command=hesapla()</code> yazarsan fonksiyon düğmeye basılmadan, pencere kurulurken bir kez çalışır ve düğme hiçbir şey yapmaz. Doğrusu parantezsiz <code>command=hesapla</code>.') + \
    p('<b>Programın tamamı.</b> Fonksiyonlar başta, pencere kurulumu ortada, <code>mainloop()</code> en sonda. Bir de “Temizle” düğmesi ekledik.') + \
    K(TKTAM, 'Python — hesap_makinesi.py (kurulu Python’da çalışır)') + \
    tw(['Deneme', 'Beklenen'], [['12 ve 5, “-”, “=”', '12 - 5 = 7'], ['7,5 ve 2, “*”', '7.5 * 2 = 15'], ['8 ve 0, “/”', 'Sıfıra bölünemez!'], ['“on” ve 3', 'Lütfen iki kutuya da sayı yaz.']]) + \
    gorev('Genişletme: (1) Üs alma (<code>**</code>) ve mod (<code>%</code>) düğmeleri ekle. (2) Son 5 işlemi bir <code>Listbox</code>’ta geçmiş olarak göster. (3) Sonucu bir düğmeyle 1. kutuya aktar, böylece zincirleme hesap yapılabilsin. (4) İleri düzey: tek kutuya yazılan “12+5” gibi bir ifadeyi <code>eval</code> kullanmadan, işaret karakterini bulup (<code>find</code>, dilim) iki sayıya ayıran basit bir ayrıştırıcı yaz.') + \
    h3('B) SQLite ile öğrenci kaydı') + \
    p('Ders 7.2’de verileri JSON dosyasında saklamıştın. Kayıt sayısı büyüdükçe arama, sıralama ve güncelleme için <b>veritabanı</b> kullanılır. SQLite, Python’la birlikte gelen (<code>import sqlite3</code>) ve bütün veriyi tek bir dosyada tutan küçük bir veritabanıdır. Veritabanına <b>SQL</b> adlı bir dille komut verilir; burada yalnızca beş komut kullanacağız.') + \
    tw(['SQL komutu', 'Ne yapar?'], [['<code>CREATE TABLE</code>', 'Tablo (sütunları belli bir çizelge) oluşturur.'], ['<code>INSERT</code>', 'Yeni satır (kayıt) ekler.'], ['<code>SELECT</code>', 'Kayıtları okur; <code>AVG</code> gibi hesaplar yapar.'], ['<code>UPDATE</code>', 'Var olan kaydı değiştirir.'], ['<code>DELETE</code>', 'Kayıt siler.']]) + \
    step(1, '<b>Bağlantı.</b> <code>sqlite3.connect("okul.db")</code> dosyayı açar; yoksa oluşturur. İş bitince <code>close()</code> ile kapatılır.' + K(SQ1, 'Python — adim1.py (kurulu Python’da çalışır)')) + \
    step(2, '<b>Tablo.</b> <code>IF NOT EXISTS</code> sayesinde program her açıldığında tablo yeniden kurulmaya çalışılmaz. <code>no</code> sütununu SQLite kendisi artırır. Değişiklikler <code>commit()</code> ile dosyaya yazılır.' + K(SQ2, 'Python — adim2.py')) + \
    step(3, '<b>Kayıt eklemek.</b> Değerler SQL yazısının içine konmaz; yerlerine <code>?</code> yazılır ve değerler ayrı bir demet olarak verilir.' + K(SQ3, 'Python — adim3.py (parça)')) + \
    warn('<b>SQL enjeksiyonu.</b> Kullanıcının yazdığını f-string ya da <code>+</code> ile SQL komutunun içine koyma. Kötü niyetli biri ad yerine SQL komutu yazarak tabloyu okuyabilir ya da silebilir. <code>?</code> işaretli parametreler bunu önler: değer her zaman veri olarak işlenir, komut olarak değil.' + K(SQ3K, 'Python — yapılmaması gereken')) + \
    step(4, '<b>Listelemek ve ortalama.</b> <code>fetchall()</code> bütün satırları demetlerden oluşan bir liste olarak verir (Ders 5.6’daki açma ile döngüde kullanılır). <code>AVG(puan)</code> ortalamayı veritabanına hesaplatır; tablo boşsa <code>None</code> gelir.' + K(SQ4, 'Python — adim4.py (parça)')) + \
    step(5, '<b>Güncellemek ve silmek.</b> <code>WHERE</code> hangi kaydın değişeceğini seçer; <b>unutulursa bütün kayıtlar</b> değişir ya da silinir. <code>rowcount</code> kaç kaydın etkilendiğini söyler.' + K(SQ5, 'Python — adim5.py (parça)')) + \
    p('<b>Programın tamamı.</b> Veritabanı işleri ayrı fonksiyonlarda; kullanıcıyla konuşan kısım (<code>menu</code>) ayrı. Böylece veritabanı fonksiyonları tek tek denenebilir ve ileride Tkinter arayüzüne bağlanabilir.') + \
    K(SQTAM, 'Python — ogrenci_kaydi.py (kurulu Python’da çalışır)') + \
    box('note', 'Kişisel veri (KVKK)', p('Ders 7.5’te gördüğün gibi ad, okul numarası ve not <b>kişisel veridir</b> ve 6698 sayılı KVKK ile korunur. Bu atölyede <b>gerçek öğrenci verisi kullanma</b>: “Ada Deneme”, “Kerem Örnek” gibi uydurma adlar yaz. <code>okul.db</code> dosyasını paylaşma, Git deposuna gönderme (<code>.gitignore</code>’a ekle; Ders 7.6).')) + \
    gorev('Genişletme: (1) Ada göre arama ekle (<code>WHERE ad LIKE ?</code>, parametre <code>"%" + parca + "%"</code>). (2) En yüksek puanlı üç öğrenciyi listele (<code>ORDER BY puan DESC LIMIT 3</code>). (3) Sınıflara göre ortalama (<code>GROUP BY sinif</code>). (4) Kayıtları bir JSON dosyasına dışa aktar (Ders 7.2). (5) İleri düzey: menüyü A bölümündeki gibi bir Tkinter penceresine dönüştür; veritabanı fonksiyonlarına dokunmadan.')

EKLER = [
 {'id': 'ek-kazanim', 'title': 'Öğretmen için: Ders kazanımları', 'html': ek_kazanim},
 {'id': 'ek-sure', 'title': 'Öğretmen için: Süre planı', 'html': ek_sure},
 {'id': 'ek-rubrik', 'title': 'Öğretmen için: Proje değerlendirme ölçeği (100 puan)', 'html': ek_rubrik},
 {'id': 'ek-atolye', 'title': 'İsteğe bağlı atölye: Kendi bilgisayarında', 'html': ek_atolye},
]
