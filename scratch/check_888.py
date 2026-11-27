# -*- coding: utf-8 -*-
import os

target = '8881122722'
production_dirs = ['assets', 'layout', 'sections', 'snippets', 'templates', 'indigo-books-shopify-theme']
production_files = ['preview.html', 'store_modals_and_search.py', 'sync_preview_to_shopify.py', 'editorial_video_theme.py', 'build_html_generator.py', 'store_scripts.py']

matches = []
for p in production_files:
    if os.path.exists(p):
        with open(p, 'r', encoding='utf-8', errors='ignore') as f:
            for idx, line in enumerate(f, 1):
                if target in line:
                    matches.append((p, idx, line.strip()))

for d in production_dirs:
    if os.path.exists(d):
        for root, _, files in os.walk(d):
            for f in files:
                if f.endswith(('.zip', '.png', '.jpg', '.mp4', '.sqlite3', '.pyc')): continue
                fp = os.path.join(root, f)
                with open(fp, 'r', encoding='utf-8', errors='ignore') as fh:
                    for idx, line in enumerate(fh, 1):
                        if target in line:
                            matches.append((fp, idx, line.strip()))

print(f"Total occurrences of 8881122722 in production: {len(matches)}")
for m in matches:
    print(m)
