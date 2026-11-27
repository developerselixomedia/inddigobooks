# -*- coding: utf-8 -*-
import glob

for f in glob.glob('*.py') + glob.glob('assets/*.js'):
    with open(f, 'r', encoding='utf-8', errors='ignore') as fh:
        text = fh.read()
        if 'toggleMobileDrawer' in text:
            print("Found toggleMobileDrawer in", f)
