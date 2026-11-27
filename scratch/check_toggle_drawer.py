# -*- coding: utf-8 -*-
with open('store_scripts.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('function toggleMobileDrawer')
print("toggleMobileDrawer in store_scripts.py:", pos)
if pos != -1:
    print(text[pos:pos+400])
