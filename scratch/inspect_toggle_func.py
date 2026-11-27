# -*- coding: utf-8 -*-
with open('editorial_video_theme.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('window.toggleMobileDrawer = function')
print(text[pos:pos+600])
