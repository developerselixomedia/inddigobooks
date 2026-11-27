# -*- coding: utf-8 -*-
with open('layout/theme.liquid', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('.site-navbar {')
if pos == -1:
    pos = text.find('.site-navbar')
print("Position:", pos)
print(text[pos:pos+400])
