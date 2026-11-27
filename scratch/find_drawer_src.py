# -*- coding: utf-8 -*-
import glob

for f in glob.glob('*.py'):
    with open(f, 'r', encoding='utf-8', errors='ignore') as fh:
        text = fh.read()
        if 'Slide-out Mobile Navigation Drawer' in text:
            print("Found in", f)
