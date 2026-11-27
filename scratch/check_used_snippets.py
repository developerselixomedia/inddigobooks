import os, glob, re

all_snippets = set(os.listdir('snippets'))
used_snippets = set()

files_to_check = []
for sd in ['layout', 'sections', 'snippets', 'templates']:
    for root, dirs, files in os.walk(sd):
        for f in files:
            files_to_check.append(os.path.join(root, f))

pattern = re.compile(r'\{%\s*(?:render|include)\s+[\'"]([^\'"]+)[\'"]')
for fp in files_to_check:
    try:
        with open(fp, 'r', encoding='utf-8') as f:
            c = f.read()
            matches = pattern.findall(c)
            for m in matches:
                used_snippets.add(m + '.liquid')
    except:
        pass

print(f"Total snippets: {len(all_snippets)}")
print(f"Referenced snippets: {len(used_snippets)}")
orphan = all_snippets - used_snippets
print(f"Orphan snippets: {len(orphan)}")
