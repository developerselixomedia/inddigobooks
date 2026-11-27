# -*- coding: utf-8 -*-
with open('assets/theme.css', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('v2-drawer-logo-img')
print("pos of v2-drawer-logo-img in theme.css:", pos)
if pos != -1:
    print(text[pos-50:pos+300])
