# -*- coding: utf-8 -*-
"""Seviye projeleri (Seviye 1–6): her seviyenin son dersinde, “Sonraki derse köprü”den önce. Not/öğrenci dışı temalar seçildi
(ATM, kafe, akıllı ev, harcama, kütüphane, stok). Örnek çözümler derlemede çalıştırılır; öğrenci PDF’inde (`kkq ogc`) çıkarılır.
Yalnız o seviyeye kadar öğretilen konular kullanılır."""
from kit import py, p, h3, ol, box, alg, ogretmene
from fg import fg

def proje(no, ad, amac, ozellik, test, sure, cozum):
    return box('task', 'Seviye %d projesi: %s' % (no, ad),
               p(amac) + h3('Program şunları yapmalı') + ol(*ozellik) + h3('Kendini dene') + p(test) +
               p('<b>Süre:</b> %s. Puanlama için Ekler’deki 100 puanlık proje ölçeği kullanılabilir. Önce kâğıt üzerinde algoritmayı yaz, sonra kodla; her özelliği ekledikçe çalıştırıp dene.' % sure) +
               ogretmene('<details class="kkq ogc"><summary>Örnek çözüm</summary><div>%s</div></details>' % cozum, 'Projenin örnek çözümü'))

I = 'Integer'
def dec(t, ad): return ('dec', t, ad)
def gir(v): return ('in', v)
def yaz(e): return ('out', e)
def ata(v, e): return ('set', v, e)
def ise(k, a, b=()): return ('if', k, list(a), list(b))
def dongu(k, *g): return ('while', k, list(g))

ATM = [dec(I, 'sifre, hak, bakiye, tutar'), ata('hak', '3'), ata('bakiye', '1500'), gir('sifre'),
       dongu('sifre != 1234 and hak > 1', ata('hak', 'hak - 1'), yaz('"Yanlış şifre. Kalan hak: " & hak'), gir('sifre')),
       ise('sifre == 1234',
           [gir('tutar'),
            ise('tutar % 20 != 0', [yaz('"Tutar 20 TL’nin katı olmalı"')],
                [ise('tutar > bakiye', [yaz('"Yetersiz bakiye"')], [ata('bakiye', 'bakiye - tutar'), yaz('"Paranızı alın. Kalan bakiye: " & bakiye')])])],
           [yaz('"Kartınız bloke edildi"')])]

P = {}
P['1.5'] = proje(1, 'ATM’den para çekme',
  'Bir bankamatiğin para çekme algoritmasını tasarla ve akış şemasını çiz (kâğıtta ya da Flowgorithm’de). Kart şifresi 1234, hesapta 1500 TL var.',
  ['Şifreyi sor; yanlışsa toplam 3 hak tanı, her yanlışta kalan hakkı söyle.', 'Üç kez yanlış girilirse “Kartınız bloke edildi” yaz.',
   'Şifre doğruysa çekilecek tutarı sor. Tutar 20 TL’nin katı değilse uyar (ATM’de 20’lik banknot var).', 'Tutar bakiyeden büyükse “Yetersiz bakiye”, değilse yeni bakiyeyi yaz.'],
  'Şu girişlerle izle: (1) 1234, 200 → kalan 1300 · (2) 1111, 1234, 2000 → yetersiz bakiye · (3) 1234, 150 → 20’nin katı değil · (4) 1, 2, 3 → bloke.',
  'bir ders saati (algoritma 15 dk, şema 25 dk)',
  fg('proje-s1-atm', 'ATM’den para çekme', ATM,
     [([1234, 200], ['Paranızı alın. Kalan bakiye: 1300']), ([1111, 1234, 2000], ['Yanlış şifre. Kalan hak: 2', 'Yetersiz bakiye']),
      ([1234, 150], ['Tutar 20 TL’nin katı olmalı']), ([1, 2, 3], ['Yanlış şifre. Kalan hak: 2', 'Yanlış şifre. Kalan hak: 1', 'Kartınız bloke edildi'])],
     seviye='Seviye projesi'))

P['2.8'] = proje(2, 'Kafe sipariş fişi',
  'Okul kantini için sipariş fişi yazdıran bir program yaz. Fiyatlar sabit: çay 15 TL, tost 60 TL, su 10 TL. Sipariş masadaki kişi sayısına bölüştürülecek.',
  ['Kullanıcıdan çay, tost ve su adedini ve masadaki kişi sayısını al.', 'Her satırda ürün, adet ve tutarı hizalı yazdır (f-string genişlikleriyle).',
   'Ara toplamı, %10 hizmet bedelini ve genel toplamı bul.', 'Kişi başına düşen tutarı iki ondalıkla yazdır.'],
  '3 çay, 2 tost, 1 su ve 4 kişi için genel toplam 192.5 TL, kişi başı 48.12 TL olmalı. Hesabı önce hesap makinesiyle yap, sonra programla karşılaştır.',
  'bir ders saati',
  py('cay = int(input("Çay adedi: "))\ntost = int(input("Tost adedi: "))\nsu = int(input("Su adedi: "))\nkisi = int(input("Kişi sayısı: "))\n\n'
     'ara = cay * 15 + tost * 60 + su * 10\nhizmet = ara * 0.10\ntoplam = ara + hizmet\n\n'
     'print("=" * 26)\nprint(f"{\'Çay\':<8}{cay:>4} x 15 {cay * 15:>7}")\nprint(f"{\'Tost\':<8}{tost:>4} x 60 {tost * 60:>7}")\nprint(f"{\'Su\':<8}{su:>4} x 10 {su * 10:>7}")\nprint("-" * 26)\n'
     'print(f"{\'Ara toplam\':<18}{ara:>8.2f}")\nprint(f"{\'Hizmet %10\':<18}{hizmet:>8.2f}")\nprint(f"{\'TOPLAM\':<18}{toplam:>8.2f}")\nprint(f"{\'Kişi başı\':<18}{toplam / kisi:>8.2f}")\nprint("=" * 26)',
     inp=['3', '2', '1', '4'], name='kafe_fis.py'))

P['3.6'] = proje(3, 'Akıllı ev kontrol paneli',
  'Bir akıllı evin sensörlerinden gelen değerlere göre karar veren bir kontrol programı yaz.',
  ['Sıcaklık (°C), nem (%), saat (0–23) ve kapının açık olup olmadığını (evet/hayır) sor; cevap büyük ya da küçük harfle yazılabilsin.',
   'Sıcaklık 18’in altındaysa “Kombi açılıyor”, 26’nın üstündeyse “Klima açılıyor”, arasındaysa “Sıcaklık ideal” yaz.',
   'Nem %30’un altındaysa “Hava kuru”, %60’ın üstündeyse “Hava nemli, havalandır” uyarısı ver.',
   'Kapı açıksa ve saat 23–6 arasındaysa “ALARM: gece kapı açık!”, gündüz açıksa “Kapı açık” yaz.', 'Saat 0–23 dışında girilirse “Geçersiz saat” yazıp karar vermesin.'],
  'Sınır değerleri dene: sıcaklık 18 ve 26, nem 30 ve 60, saat 23, 6 ve 7. Her biri hangi mesajı vermeli? Önce tahmin et, sonra çalıştır.',
  'bir ders saati',
  py('sicaklik = float(input("Sıcaklık: "))\nnem = int(input("Nem: "))\nsaat = int(input("Saat: "))\nkapi = input("Kapı açık mı (evet/hayır): ").lower()\n\n'
     'if saat < 0 or saat > 23:\n    print("Geçersiz saat")\nelse:\n    if sicaklik < 18:\n        print("Kombi açılıyor")\n    elif sicaklik > 26:\n        print("Klima açılıyor")\n    else:\n        print("Sıcaklık ideal")\n\n'
     '    if nem < 30:\n        print("Hava kuru")\n    elif nem > 60:\n        print("Hava nemli, havalandır")\n\n'
     '    if kapi == "evet":\n        if saat >= 23 or saat <= 6:\n            print("ALARM: gece kapı açık!")\n        else:\n            print("Kapı açık")',
     inp=['16.5', '65', '23', 'EVET'], name='akilli_ev.py'))

P['4.8'] = proje(4, 'Günlük harcama takibi',
  'Gün boyunca yapılan harcamaları kaydeden menülü bir program yaz. (Liste henüz yok; toplamları değişkenlerde tut.)',
  ['Menü: 1 Harcama ekle, 2 Özet, 3 Çıkış. Menüyü bir fonksiyon (<code>menu_yaz()</code>) yazdırsın; program “Çıkış” seçilene kadar dönsün.',
   'Harcama eklerken tutar 0 ya da negatifse “Tutar pozitif olmalı” deyip kaydetmesin.',
   'Özet seçilince harcama adedini, toplamı, ortalamayı ve en büyük harcamayı yazsın. Hiç harcama yoksa “Henüz harcama yok” yazsın.',
   'Toplam 500 TL’yi geçtiği an bir kez “Günlük bütçe aşıldı!” uyarısı versin.', 'Menüde olmayan bir seçim girilirse “Geçersiz seçim” yazsın.'],
  'Sırayla 1 → 120, 1 → −5, 1 → 400, 2, 7, 3 gir. Bütçe uyarısı 400’ü eklerken çıkmalı; özette 2 harcama, toplam 520, ortalama 260, en büyük 400 görünmeli.',
  'iki ders saati',
  py('def menu_yaz():\n    print("1 Harcama ekle | 2 Özet | 3 Çıkış")\n\nadet = 0\ntoplam = 0\nen_buyuk = 0\nuyarildi = False\n\n'
     'while True:\n    menu_yaz()\n    secim = input("Seçim: ")\n    if secim == "1":\n        tutar = float(input("Tutar: "))\n        if tutar <= 0:\n            print("Tutar pozitif olmalı")\n            continue\n'
     '        adet += 1\n        toplam += tutar\n        if tutar > en_buyuk:\n            en_buyuk = tutar\n        if toplam > 500 and not uyarildi:\n            print("Günlük bütçe aşıldı!")\n            uyarildi = True\n'
     '    elif secim == "2":\n        if adet == 0:\n            print("Henüz harcama yok")\n        else:\n            print(f"{adet} harcama, toplam {toplam:.2f}, ortalama {toplam / adet:.2f}, en büyük {en_buyuk:.2f}")\n'
     '    elif secim == "3":\n        print("Güle güle")\n        break\n    else:\n        print("Geçersiz seçim")',
     inp=['1', '120', '1', '-5', '1', '400', '2', '7', '3'], name='harcama.py'))

P['5.10'] = proje(5, 'Okul kütüphanesi',
  'Okul kütüphanesinin kitaplarını ve ödünç işlemlerini tutan bir program yaz. Veriler program içinde hazır gelsin; işlemler komutla yapılsın.',
  ['Kitaplar bir sözlükte dursun: kitap adı → <code>"rafta"</code> ya da ödünç alan üyenin adı. Üyeler de bir kümede dursun.',
   'Komutlar: <code>liste</code> (kitapları alfabetik sırayla durumuyla yaz), <code>odunc</code> (kitap ve üye sor), <code>iade</code> (kitap sor), <code>rapor</code>, <code>son</code>.',
   'Ödünçte denetle: kitap var mı, rafta mı, üye kayıtlı mı? Bir üye en çok 2 kitap alabilsin.', 'Rapor şunları yazsın: raftaki kitap sayısı, ödünçteki kitaplar ile kimde oldukları (bunu liste üreteciyle bul) ve en çok kitabı olan üye.'],
  'Hazır veride “Sefiller” Ece’de olsun. Ece’ye iki kitap daha vermeyi dene: ikincisi reddedilmeli. Olmayan bir kitabı ve kayıtsız bir üyeyi dene.',
  'iki ders saati',
  py('kitaplar = {"Sefiller": "Ece", "Simyacı": "rafta", "Küçük Prens": "rafta", "Kuyucaklı Yusuf": "rafta"}\nuyeler = {"Ece", "Can", "Ali"}\n\n'
     'while True:\n    komut = input("Komut (liste/odunc/iade/rapor/son): ").strip().lower()\n    if komut == "liste":\n        for ad in sorted(kitaplar):\n            print(f"  {ad:16} {kitaplar[ad]}")\n'
     '    elif komut == "odunc":\n        kitap = input("Kitap: ").strip()\n        uye = input("Üye: ").strip().title()\n        elinde = list(kitaplar.values()).count(uye)\n'
     '        if kitap not in kitaplar:\n            print("Böyle bir kitap yok")\n        elif kitaplar[kitap] != "rafta":\n            print("Kitap ödünçte:", kitaplar[kitap])\n        elif uye not in uyeler:\n            print("Kayıtlı üye değil")\n'
     '        elif elinde >= 2:\n            print(uye, "zaten 2 kitap almış")\n        else:\n            kitaplar[kitap] = uye\n            print(kitap, "→", uye)\n'
     '    elif komut == "iade":\n        kitap = input("Kitap: ").strip()\n        if kitaplar.get(kitap, "rafta") == "rafta":\n            print("Bu kitap ödünçte değil")\n        else:\n            kitaplar[kitap] = "rafta"\n            print("İade alındı")\n'
     '    elif komut == "rapor":\n        oduncte = [(k, u) for k, u in kitaplar.items() if u != "rafta"]\n        print("Rafta:", len(kitaplar) - len(oduncte))\n        for k, u in sorted(oduncte):\n            print(" ", k, "→", u)\n'
     '        sayim = {u: list(kitaplar.values()).count(u) for u in uyeler}\n        enc = max(sorted(sayim), key=sayim.get)\n        print("En çok kitabı olan:", enc, sayim[enc])\n'
     '    elif komut == "son":\n        break\n    else:\n        print("Bilinmeyen komut")',
     inp=['odunc', 'Simyacı', 'ece', 'odunc', 'Küçük Prens', 'Ece', 'odunc', 'Harry', 'Can', 'odunc', 'Kuyucaklı Yusuf', 'Zeynep', 'rapor', 'iade', 'Sefiller', 'liste', 'son'], name='kutuphane.py'))

P['6.8'] = proje(6, 'Market stok takibi',
  'Küçük bir marketin stoklarını yöneten, her işi ayrı bir fonksiyona bölünmüş ve hatalı girişte çökmeyen bir program yaz.',
  ['Stok bir sözlükte dursun: ürün → <code>{"adet": …, "fiyat": …}</code>.', '<code>sayi_al(mesaj)</code>: kullanıcı geçerli bir pozitif tam sayı girene kadar sorsun (<code>try-except ValueError</code>).',
   '<code>satis(stok, urun, adet)</code>: stok yetiyorsa düşsün ve tutarı <b>döndürsün</b>; yetmiyorsa ya da ürün yoksa <code>None</code> döndürsün.',
   '<code>kritik(stok, sinir=5)</code>: adedi sınırın altındaki ürünleri liste olarak döndürsün.', 'Ana program: satış yapsın, günün cirosunu toplasın, sonunda kritik ürünleri yazsın.'],
  'Adet sorusuna “iki”, “-3” ve “0” girip programın çökmediğini, tekrar sorduğunu gör. Stoktan fazla satmayı dene.',
  'iki ders saati',
  py('stok = {"ekmek": {"adet": 20, "fiyat": 15}, "süt": {"adet": 6, "fiyat": 40}, "yumurta": {"adet": 3, "fiyat": 90}}\n\n'
     'def sayi_al(mesaj):\n    while True:\n        try:\n            n = int(input(mesaj))\n            if n > 0:\n                return n\n            print("Pozitif bir sayı gir")\n        except ValueError:\n            print("Lütfen rakamla yaz")\n\n'
     'def satis(stok, urun, adet):\n    if urun not in stok or stok[urun]["adet"] < adet:\n        return None\n    stok[urun]["adet"] -= adet\n    return adet * stok[urun]["fiyat"]\n\n'
     'def kritik(stok, sinir=5):\n    return [u for u in stok if stok[u]["adet"] < sinir]\n\n'
     'ciro = 0\nwhile True:\n    urun = input("Ürün (bitir için boş): ").strip().lower()\n    if urun == "":\n        break\n    adet = sayi_al("Adet: ")\n    tutar = satis(stok, urun, adet)\n'
     '    if tutar is None:\n        print("Satış yapılamadı: ürün yok ya da stok yetersiz")\n    else:\n        ciro += tutar\n        print(f"{adet} {urun} = {tutar} TL")\n\n'
     'print("Günün cirosu:", ciro, "TL")\nprint("Kritik stok:", ", ".join(kritik(stok)))',
     inp=['ekmek', 'iki', '-3', '2', 'süt', '2', 'yumurta', '5', 'çay', '1', ''], name='stok.py'))
