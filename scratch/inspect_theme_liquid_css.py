# -*- coding: utf-8 -*-
with open('layout/theme.liquid', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('indigo-master-production-styles')
print("Position:", pos)
print(text[pos-100:pos+500])
