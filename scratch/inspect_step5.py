# -*- coding: utf-8 -*-
with open('sync_preview_to_shopify.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('STEP 5: Writing Streamlined sections/main-store.liquid')
print(text[pos:pos+2500])
