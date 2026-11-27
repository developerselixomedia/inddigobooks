# -*- coding: utf-8 -*-
with open('sync_preview_to_shopify.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('STEP 4: Writing Modular Assets')
print(text[pos-200:pos+800])
