# -*- coding: utf-8 -*-
with open('assets/theme.css', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('/* 2. Slide-out Mobile Navigation Drawer */')
print("Position:", pos)
print("Before:")
print(text[max(0, pos-400):pos+200])
