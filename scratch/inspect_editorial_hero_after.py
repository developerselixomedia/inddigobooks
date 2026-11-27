# -*- coding: utf-8 -*-
with open('editorial_video_theme.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('hero-book-rashmirathi')
print(text[pos:pos+2500])
