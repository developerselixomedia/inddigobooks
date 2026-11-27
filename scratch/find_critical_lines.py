with open('sync_preview_to_shopify.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"Total lines: {len(lines)}")
# Find critical_styles
for i, l in enumerate(lines):
    if 'critical_styles =' in l:
        print(f"critical_styles starts at line {i+1}")
    if 'theme_liquid_full =' in l:
        print(f"theme_liquid_full starts at line {i+1}")
        break
