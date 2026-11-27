import zipfile
import re

zip_path = r'd:\Games\indigo books\indigo-books-shopify-theme.zip'
with zipfile.ZipFile(zip_path, 'r') as z:
    all_files = set(z.namelist())
    snippets = {n[len('snippets/'):-len('.liquid')] for n in all_files if n.startswith('snippets/') and n.endswith('.liquid')}
    
    missing = {}
    pattern = re.compile(r'\{%\s*(?:render|include)\s+[\'\"]([^\'\"]+)[\'\"]')
    for n in all_files:
        if not n.endswith('.liquid'):
            continue
        c = z.read(n).decode('utf-8', errors='replace')
        calls = pattern.findall(c)
        for s in calls:
            if s not in snippets:
                if s not in missing:
                    missing[s] = []
                missing[s].append(n)

    print('Missing snippets called via render/include:')
    for s, callers in missing.items():
        print(f'Snippet "{s}" missing! Called by: {callers[:3]} (total {len(callers)})')
