# -*- coding: utf-8 -*-
with open('sync_preview_to_shopify.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('STEP 6: Writing True Global layout/theme.liquid')
print("Position:", pos)
print(text[pos:pos+1500])
