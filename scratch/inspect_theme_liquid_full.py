# -*- coding: utf-8 -*-
with open('sync_preview_to_shopify.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('theme_liquid_full =')
print("Position of theme_liquid_full =", pos)
print(text[pos:pos+1200])
