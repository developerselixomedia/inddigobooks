# -*- coding: utf-8 -*-
with open('assets/theme.css', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('/* 2. Slide-out Mobile Navigation Drawer */')
# search backwards for '@media'
media_pos = text.rfind('@media', 0, pos)
print("media_pos:", media_pos)
print("Media query text:")
print(text[media_pos:media_pos+150])
