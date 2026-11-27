# -*- coding: utf-8 -*-
with open('sync_preview_to_shopify.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos1 = text.find('rel_path = os.path.relpath(full_path, ".")')
print("pos1 (zip packaging):", pos1)
print(text[pos1-100:pos1+200])

pos2 = text.find('<!-- Global Unified Bookstore Stylesheets -->')
print("pos2 (stylesheets):", pos2)
print(text[pos2-50:pos2+350])
