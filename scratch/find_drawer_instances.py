# -*- coding: utf-8 -*-
with open('editorial_video_theme.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('toggleMobileDrawer')
while pos != -1:
    print(repr(text[pos-40:pos+80]))
    pos = text.find('toggleMobileDrawer', pos+1)
