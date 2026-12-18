# -*- coding: utf-8 -*-
"""PT Usta'nın güncel index.html dosyasından Python Usta kabuğunu yeniler.  Kullanım: python3 kabuk_al.py /yol/ptusta/index.html"""
import re, sys, os
h = open(sys.argv[1], encoding='utf-8').read()
m = re.search(r'(<script type="application/json" id="bookdata">)(.*?)(</script>)', h, re.S); h = h[:m.start(2)] + '{}' + h[m.end(2):]
h, k = re.subn(r'(?<=<script type="application/json" id="hwarsiv">).*?(?=</script>)', '{}', h, count=1, flags=re.S); assert k == 1
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kabuk.html'), 'w', encoding='utf-8').write(h); print('kabuk.html yenilendi', len(h))
