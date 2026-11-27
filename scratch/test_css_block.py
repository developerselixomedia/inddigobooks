with open('layout/theme.liquid', 'r', encoding='utf-8') as f:
    text = f.read()

import re

# Find the first style block
m = re.search(r'<style id="indigo-master-production-styles">(.*?)</style>', text, re.DOTALL)
if m:
    css = m.group(1)
    print(f"CSS length: {len(css)}")
    # Check if there is any unclosed string or unclosed url()
    # Check for quotes inside CSS
    # Check if there are illegal characters
    print("Does it contain </style> inside?", "</style>" in css)
    print("Does it contain <!-- inside?", "<!--" in css)
    print("Does it contain --> inside?", "-->" in css)
    print("Does it contain <script inside?", "<script" in css)
    print("Does it contain </script inside?", "</script" in css)
    
    # Check for url(...) statements
    urls = re.findall(r'url\((.*?)\)', css)
    print(f"Total url() in CSS: {len(urls)}")
    for u in urls[:5]:
        print("  url:", u)
else:
    print("indigo-master-production-styles NOT found!")
