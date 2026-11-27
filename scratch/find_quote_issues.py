import os, re

root_dir = r'd:\Games\indigo books'
subdirs = ['sections', 'snippets', 'layout', 'templates']

for sd in subdirs:
    p = os.path.join(root_dir, sd)
    for root, dirs, files in os.walk(p):
        for f in files:
            if not f.endswith('.liquid'):
                continue
            fpath = os.path.join(root, f)
            with open(fpath, 'r', encoding='utf-8') as fp:
                c = fp.read()
            # Find all tags: {% ... %}
            tags = re.findall(r'\{%(.*?)%\}', c, re.DOTALL)
            for t in tags:
                # Look for double-quoted strings containing single quotes
                dq_strings = re.findall(r'"([^"\n]*\'[^"\n]*)"', t)
                if dq_strings:
                    print(f"File {f}: found single quote in double quote: {dq_strings[:2]}")
                # Also check for unescaped characters or filters in render
                if ('render ' in t or 'include ' in t) and '|' in t:
                    print(f"File {f}: filter in render/include: {t[:60]}")
