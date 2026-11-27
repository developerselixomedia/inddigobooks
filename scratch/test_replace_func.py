with open('sync_preview_to_shopify.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Replace the flawed re.sub in liquidize_assets
old_func = """    def liquidize_assets(content):
        # Replace src="assets/foo.jpg" with src="{{ 'foo.jpg' | asset_url }}"
        c = re.sub(r'src=["\']assets/([^"\']+)["\']', r'src="{{ \\'\\1\\' | asset_url }}"', content)
        c = re.sub(r'src=["\']\\./assets/([^"\']+)["\']', r'src="{{ \\'\\1\\' | asset_url }}"', c)
        # Replace onerror="this.src='assets/foo.jpg'" with onerror="this.src='{{ 'foo.jpg' | asset_url }}'"
        c = re.sub(r"this\\.src=['\"]assets/([^'\"]+)['\"]", r"this.src='{{ '\\1' | asset_url }}'", c)
        c = re.sub(r"this\\.src=['\"]\\./assets/([^'\"]+)['\"]", r"this.src='{{ '\\1' | asset_url }}'", c)"""

# Let's inspect the exact lines in sync_preview_to_shopify.py
pos = code.find('def liquidize_assets')
print("Current liquidize_assets in file:")
print(code[pos:pos+450])
