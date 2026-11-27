# -*- coding: utf-8 -*-
with open('sync_preview_to_shopify.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('layout/theme.liquid')
while pos != -1:
    print("Found 'layout/theme.liquid' at", pos)
    print(repr(text[pos-100:pos+150]))
    pos = text.find('layout/theme.liquid', pos+1)
