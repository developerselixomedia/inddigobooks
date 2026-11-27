# -*- coding: utf-8 -*-
with open('preview.html', 'r', encoding='utf-8') as f:
    text = f.read()

head_start = text.find('<head>')
head_end = text.find('</head>')
head = text[head_start:head_end]

import re
styles = re.findall(r'<style[^>]*>.*?</style>', head, re.DOTALL)
print(f"Total <style> blocks in preview.html head: {len(styles)}")
for i, s in enumerate(styles):
    print(f"  Style block {i+1}: {len(s)} chars, starts with: {s[:60]}")
