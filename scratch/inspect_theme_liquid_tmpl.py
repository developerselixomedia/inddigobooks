# -*- coding: utf-8 -*-
with open('sync_preview_to_shopify.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('theme_liquid_content = f"""<!doctype html>')
print("Position:", pos)
print(text[pos:pos+2500])
