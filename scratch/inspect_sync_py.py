import sys, os
sys.path.insert(0, os.path.abspath('.'))

with open("sync_preview_to_shopify.py", "r", encoding="utf-8") as f:
    code = f.read()

# Let's inspect where cdn_lines and theme_liquid_full are built
print("sync_preview_to_shopify.py length:", len(code))
