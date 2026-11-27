# -*- coding: utf-8 -*-
with open('preview.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('id="editorial-scatter-hero"')
print("pos:", pos)
if pos != -1:
    print(text[pos-50:pos+2000])
