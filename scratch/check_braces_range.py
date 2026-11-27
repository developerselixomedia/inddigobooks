# -*- coding: utf-8 -*-
with open('assets/theme.css', 'r', encoding='utf-8') as f:
    text = f.read()

sub = text[218261:246323]
print("Open braces between 218261 and 246323:", sub.count('{'))
print("Close braces between 218261 and 246323:", sub.count('}'))
