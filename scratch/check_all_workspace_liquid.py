import os, re

all_liquid_files = []
for root, dirs, files in os.walk('.'):
    if any(p in root for p in ['.git', '__pycache__', 'scratch']):
        continue
    for f in files:
        if f.endswith('.liquid'):
            all_liquid_files.append(os.path.join(root, f))

print(f"Total liquid files found in workspace: {len(all_liquid_files)}")

broken_files = {}

for path in all_liquid_files:
    with open(path, 'r', encoding='utf-8', errors='ignore') as fl:
        content = fl.read()
        
    errs = []
    # 1. Unmatched {{ and }}
    o_double = len(re.findall(r'\{\{', content))
    c_double = len(re.findall(r'\}\}', content))
    if o_double != c_double:
        errs.append(f"Unmatched {{{{ ({o_double}) vs }}}} ({c_double})")
        
    # 2. Unmatched {% and %}
    o_tag = len(re.findall(r'\{%', content))
    c_tag = len(re.findall(r'%\}', content))
    if o_tag != c_tag:
        errs.append(f"Unmatched {{% ({o_tag}) vs %}} ({c_tag})")
        
    # 3. Check for raw tags or broken mailto patterns
    if 'mailto:info@indigobooks.com ' in content:
        errs.append("Found broken 'mailto:info@indigobooks.com ' with missing tag delimiters")
        
    if errs:
        broken_files[path] = errs

print(f"\nTotal broken files: {len(broken_files)}")
for p, errs in broken_files.items():
    print(f"\n{p}:")
    for e in errs:
        print("  -", e)
