import os, glob, json, re

all_sections = set(os.listdir('sections'))
used_sections = set()

# 1. From templates/*.json
for tf in glob.glob('templates/*.json'):
    with open(tf, 'r', encoding='utf-8') as f:
        data = json.load(f)
        for s_id, s_info in data.get('sections', {}).items():
            used_sections.add(s_info['type'] + '.liquid')

# 2. From layout/*.liquid (section 'xyz')
for lf in glob.glob('layout/*.liquid'):
    with open(lf, 'r', encoding='utf-8') as f:
        c = f.read()
        secs = re.findall(r'\{%\s*section\s+[\'"]([^\'"]+)[\'"]', c)
        for s in secs:
            used_sections.add(s + '.liquid')

# 3. From other sections (nested section or render)
for sf in glob.glob('sections/*.liquid'):
    with open(sf, 'r', encoding='utf-8') as f:
        c = f.read()
        secs = re.findall(r'\{%\s*section\s+[\'"]([^\'"]+)[\'"]', c)
        for s in secs:
            used_sections.add(s + '.liquid')

print(f"Total sections: {len(all_sections)}")
print(f"Used sections: {len(used_sections)}")
print("Used sections list:", sorted(list(used_sections)))
unused = all_sections - used_sections
print(f"Unused sections ({len(unused)}):", sorted(list(unused)))
