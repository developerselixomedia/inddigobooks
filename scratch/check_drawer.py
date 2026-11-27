# -*- coding: utf-8 -*-
with open('preview.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('id="v2MobileDrawer"')
print("pos of v2MobileDrawer in preview.html:", pos)
print("Context:")
print(text[max(0, pos-200):pos+150])
