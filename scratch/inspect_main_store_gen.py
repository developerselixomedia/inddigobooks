# -*- coding: utf-8 -*-
with open('sync_preview_to_shopify.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('sections/main-store.liquid')
while pos != -1:
    print("Found 'sections/main-store.liquid' at", pos)
    print(repr(text[pos-80:pos+120]))
    pos = text.find('sections/main-store.liquid', pos+1)
