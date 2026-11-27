# -*- coding: utf-8 -*-
with open('sync_preview_to_shopify.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('theme_liquid_full =')
css_pos = text.find('Global Unified Bookstore Stylesheets', pos)
print(text[css_pos-200:css_pos+800])
