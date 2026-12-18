# -*- coding: utf-8 -*-
"""Süper adminin Yönetim > Öğretmen çözümleri kartına yapıştıracağı çözüm kodunu yazar (build.py üretir; cozum/ git'e girmez)."""
import json, os
d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cozum', 'anahtar.json'), encoding='utf-8'))
print(d['kod'])
