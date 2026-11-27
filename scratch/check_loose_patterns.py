# -*- coding: utf-8 -*-
import os, re

patterns = [r'8933', r'\+91\s*8933', r'89330\s*63306']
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
                    for p in patterns:
                        if re.search(p, line):
                            matches.append((fp, idx, line.strip()))
                            break
        except Exception:
            pass

print(f"Total loose phone pattern matches: {len(matches)}")
for fp, idx, line in matches:
    print(f"  {fp}:{idx}: {line[:100]}")
