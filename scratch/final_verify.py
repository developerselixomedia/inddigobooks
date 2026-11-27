# -*- coding: utf-8 -*-
with open('layout/theme.liquid', 'r', encoding='utf-8') as f:
    tl = f.read()
assert 'id="indigo-master-production-styles"' in tl, 'Missing inline master CSS!'
assert '.v2-mobile-drawer' in tl, 'Missing v2-mobile-drawer CSS in theme.liquid!'
print('layout/theme.liquid: Master production CSS embedded successfully!')

with open('sections/main-store.liquid', 'r', encoding='utf-8') as f:
    ms = f.read()
assert 'transform: translateX(-105%)' in ms, 'Missing defensive transform on mobile drawer!'
assert 'max-width: 130px' in ms, 'Missing defensive max-width on drawer logo!'
print('sections/main-store.liquid: Defensive inline styles present!')
print('Zero phone matches in layout/theme.liquid:', tl.count('8933063306') == 0)
