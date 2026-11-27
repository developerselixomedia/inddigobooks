# -*- coding: utf-8 -*-
with open('sync_preview_to_shopify.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('main_content_html =')
if pos == -1:
    pos = text.find('main_content')
print("Position:", pos)
print(text[pos:pos+500])
