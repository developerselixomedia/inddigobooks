# -*- coding: utf-8 -*-
with open('assets/theme.css', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('/* 2. Slide-out Mobile Navigation Drawer */')
cur = text.rfind('@media', 0, pos)
while cur != -1 and cur > pos - 5000:
    print("Found @media at", cur, ":", text[cur:cur+60])
    cur = text.rfind('@media', 0, cur)
