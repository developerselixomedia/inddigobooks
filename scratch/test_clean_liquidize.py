import re

test_html = '''
<img src="assets/indigo-books-logo.png" onerror="this.src='assets/logo.png'" />
<img src="./assets/hero-godan.jpg" alt="Godan" onerror="this.src='assets/hero-godan.jpg'" />
'''

def liquidize_assets(content):
    def replace_src(m):
        fname = m.group(1)
        return f'src="{{{{ \'{fname}\' | asset_url }}}}"'

    c = re.sub(r'src=["\']assets/([^"\']+)["\']', replace_src, content)
    c = re.sub(r'src=["\']\./assets/([^"\']+)["\']', replace_src, c)

    def replace_onerror(m):
        fname = m.group(1)
        return f"this.src='{{{{ \'{fname}\' | asset_url }}}}'"

    c = re.sub(r"this\.src=['\"]assets/([^'\"]+)['\"]", replace_onerror, c)
    c = re.sub(r"this\.src=['\"]\./assets/([^'\"]+)['\"]", replace_onerror, c)

    c = c.replace('8933063306', '')
    c = c.replace('+91 8933063306', 'info@indigobooks.com')
    c = c.replace('918933063306', '')
    return c

res = liquidize_assets(test_html)
print("Result:")
print(res)
print("Contains backslash?", "\\" in res)
