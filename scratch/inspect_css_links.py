# -*- coding: utf-8 -*-
with open('sync_preview_to_shopify.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('<!-- Global Unified Bookstore Stylesheets -->')
print("Position:", pos)
print(text[pos-200:pos+500])
