import zipfile
import re

zip_path = r'd:\Games\indigo books\indigo-books-shopify-theme.zip'

with zipfile.ZipFile(zip_path, 'r') as z:
    for name in sorted(z.namelist()):
        if not name.endswith('.liquid'):
            continue
        c = z.read(name).decode('utf-8', errors='replace')
        
        # Check for backslash inside liquid delimiters
        tags = re.findall(r'(\{\{.*?\}\}|\{%.*?%\})', c, re.DOTALL)
        for t in tags:
            if '\\' in t:
                print(f"BACKSLASH in {name}: {t[:100]}")
                
        # Check for unclosed strings inside tags
        # e.g. {{ 'foo } or {% render 'bar %}
        for t in tags:
            # count single quotes not preceded by backslash
            sq = t.count("'")
            dq = t.count('"')
            if sq % 2 != 0:
                print(f"ODD SINGLE QUOTES in {name}: {t}")
            if dq % 2 != 0:
                print(f"ODD DOUBLE QUOTES in {name}: {t}")
                
print("Syntax check completed.")
