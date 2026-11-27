# -*- coding: utf-8 -*-
with open('editorial_video_theme.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('Find Timeless Stories')
print("Position in editorial_video_theme.py:", pos)
if pos != -1:
    print(text[pos-100:pos+1500])
