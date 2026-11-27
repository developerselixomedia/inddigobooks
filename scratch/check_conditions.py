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
            # strip comments and raw
            c_clean = re.sub(r'\{%\s*comment\s*%\}.*?\{%\s*endcomment\s*%\}', '', c, flags=re.DOTALL)
            c_clean = re.sub(r'\{%\s*raw\s*%\}.*?\{%\s*endraw\s*%\}', '', c_clean, flags=re.DOTALL)
            
            # Find if/unless/when tags
            cond_tags = re.findall(r'\{%-?\s*(?:if|elsif|unless|when)\s+(.*?)-?%\}', c_clean)
            for cond in cond_tags:
                cond_str = cond.strip()
                if '&&' in cond_str:
                    print(f"File {f}: found && in condition: {cond_str}")
                if '||' in cond_str:
                    print(f"File {f}: found || in condition: {cond_str}")
                if '===' in cond_str:
                    print(f"File {f}: found === in condition: {cond_str}")
                if '!==' in cond_str:
                    print(f"File {f}: found !== in condition: {cond_str}")
                # Check for single = not part of ==, <=, >=, !=
                eq_matches = re.findall(r'[^=!<>]=[^=]', cond_str)
                if eq_matches:
                    print(f"File {f}: single = in condition: {cond_str}")

print("Condition check done.")
