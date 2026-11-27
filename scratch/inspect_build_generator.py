with open('build_html_generator.py', 'r', encoding='utf-8') as f:
    code = f.read()

lines = code.splitlines()
for i, l in enumerate(lines):
    if 'return' in l or 'SEARCH_AND_MODALS_HTML' in l or 'EDITORIAL_' in l or 'MASTER_' in l:
        print(f"Line {i+1}: {l.strip()}")
