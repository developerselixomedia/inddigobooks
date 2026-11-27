import os, re

matches = []
for root, dirs, files in os.walk('.'):
    if any(p in root for p in ['.git', '__pycache__', 'scratch', 'blocks']):
        continue
    for f in files:
        if f.endswith(('.liquid', '.json')):
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8', errors='ignore') as fl:
                c = fl.read()
                if 'blocks/' in c or "render 'block" in c:
                    matches.append(p)

print(f"References to blocks in theme: {len(matches)}")
for m in matches:
    print("  ", m)
