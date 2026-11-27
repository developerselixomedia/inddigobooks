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
            
            # Find all {{ ... }}
            var_outputs = re.findall(r'\{\{(.*?)\}\}', c_clean, re.DOTALL)
            for v in var_outputs:
                # Check for syntax errors: e.g. empty {{ }}, unclosed quotes, or trailing pipes
                v_str = v.strip()
                if not v_str:
                    print(f"File {f}: empty variable output {{ }}")
                if v_str.endswith('|'):
                    print(f"File {f}: trailing pipe in variable output: {v}")
                if v_str.startswith('|'):
                    print(f"File {f}: leading pipe in variable output: {v}")
                # check quote parity
                sq = v_str.count("'")
                dq = v_str.count('"')
                if sq % 2 != 0:
                    print(f"File {f}: odd single quotes in {{ {v_str} }}")
                if dq % 2 != 0:
                    print(f"File {f}: odd double quotes in {{ {v_str} }}")

print("Variable output check done.")
