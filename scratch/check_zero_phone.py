# -*- coding: utf-8 -*-
import os

target = '8933063306'
matches = []

for root, dirs, files in os.walk('.'):
    if '.git' in dirs: dirs.remove('.git')
    if 'scratch' in dirs: dirs.remove('scratch')
    for f in files:
        if f.endswith(('.zip', '.png', '.jpg', '.mp4', '.sqlite3', '.pyc')): continue
        fp = os.path.join(root, f)
        try:
            with open(fp, 'r', encoding='utf-8', errors='ignore') as fh:
                for idx, line in enumerate(fh, 1):
                    if target in line:
                        matches.append((fp, idx, line.strip()))
        except Exception:
            pass

print(f"Total occurrences of '{target}' found: {len(matches)}")
for fp, idx, line in matches:
    print(f"  {fp}:{idx}: {line[:100]}")
