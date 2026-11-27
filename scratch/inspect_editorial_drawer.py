# -*- coding: utf-8 -*-
with open('editorial_video_theme.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('function toggleMobileDrawer')
print("Position in editorial_video_theme.py:", pos)
print(text[pos:pos+500])
