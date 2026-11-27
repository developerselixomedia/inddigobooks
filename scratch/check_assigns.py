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
            
            # Find assign tags
            assign_tags = re.findall(r'\{%-?\s*assign\s+(.*?)-?%\}', c_clean)
            for a in assign_tags:
                a_str = a.strip()
                # Check for and / or outside strings
                # replace strings with ""
                without_strings = re.sub(r'"[^"]*"|\'[^\']*\'', '""', a_str)
                if re.search(r'\b(and|or)\b', without_strings):
                    print(f"File {f}: found and/or in assign: {a_str}")
                if '&&' in without_strings or '||' in without_strings:
                    print(f"File {f}: found &&/|| in assign: {a_str}")

print("Assign check done.")
