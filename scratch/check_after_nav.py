# -*- coding: utf-8 -*-
with open('preview.html', 'r', encoding='utf-8') as f:
    html = f.read()

nav_end = html.find('</header>') + len('</header>')
print("After nav_end:")
print(html[nav_end:nav_end+600])
