with open('layout/theme.liquid', 'r', encoding='utf-8') as f:
    text = f.read()

import re

# Measure sizes of components in theme.liquid
css_block = re.search(r'<style id="indigo-master-production-styles">(.*?)</style>', text, re.DOTALL)
css_len = len(css_block.group(1)) if css_block else 0
print(f"Master CSS block length: {css_len} bytes ({css_len / 1024:.2f} KB)")

# Rest of the file
rest_len = len(text) - css_len
print(f"Rest of theme.liquid: {rest_len} bytes ({rest_len / 1024:.2f} KB)")

# Find all other large blocks in rest of file
scripts = re.findall(r'<script[^>]*>(.*?)</script>', text, re.DOTALL)
total_script_len = sum(len(s) for s in scripts)
print(f"Total script length in theme.liquid: {total_script_len} bytes ({total_script_len / 1024:.2f} KB)")
for i, s in enumerate(scripts):
    if len(s) > 2000:
        print(f"  Script {i} length: {len(s)} bytes ({len(s)/1024:.2f} KB)")
        print("  Snippet:", s.strip()[:100].replace('\n', ' '))
