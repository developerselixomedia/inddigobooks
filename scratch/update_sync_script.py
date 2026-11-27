with open('sync_preview_to_shopify.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Replace liquidize_assets in sync_preview_to_shopify.py
old_fn_start = code.find('    def liquidize_assets(content):')
old_fn_end = code.find('    navbar_liquid = liquidize_assets(navbar_html)')

new_fn = """    def liquidize_assets(content):
        def replace_src(m):
            fname = m.group(1)
            return f'src="{{{{ \\'{fname}\\' | asset_url }}}}"'

        c = re.sub(r'src=["\']assets/([^"\']+)["\']', replace_src, content)
        c = re.sub(r'src=["\']\\./assets/([^"\']+)["\']', replace_src, c)

        def replace_onerror(m):
            fname = m.group(1)
            return f"this.src='{{{{ \\'{fname}\\' | asset_url }}}}'"

        c = re.sub(r"this\\.src=['\"]assets/([^'\"]+)['\"]", replace_onerror, c)
        c = re.sub(r"this\\.src=['\"]\\./assets/([^'\"]+)['\"]", replace_onerror, c)

        # Clean any accidental double quote nests or backslashes
        c = c.replace(r"\\'", "'")
        c = c.replace('onerror="this.src="{{', "onerror=\\"this.src='{{")
        c = c.replace('}}""', "}}'\\"")

        # Ensure zero occurrences of phone number 8933063306
        c = c.replace('8933063306', '')
        c = c.replace('+91 8933063306', 'info@indigobooks.com')
        c = c.replace('918933063306', '')
        return c\n\n"""

code_updated = code[:old_fn_start] + new_fn + code[old_fn_end:]
with open('sync_preview_to_shopify.py', 'w', encoding='utf-8') as f:
    f.write(code_updated)

print("sync_preview_to_shopify.py updated with clean liquidize_assets!")
