with open('sync_preview_to_shopify.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Replace required_dirs
old_dirs = 'required_dirs = ["assets", "layout", "sections", "snippets", "templates", "config", "blocks", "locales"]'
new_dirs = 'required_dirs = ["assets", "layout", "sections", "snippets", "templates", "config", "locales"]'

if old_dirs in code:
    code = code.replace(old_dirs, new_dirs)
    with open('sync_preview_to_shopify.py', 'w', encoding='utf-8') as f:
        f.write(code)
    print("Updated required_dirs in sync_preview_to_shopify.py (removed non-standard blocks/)")
else:
    print("Could not find required_dirs in sync_preview_to_shopify.py")
